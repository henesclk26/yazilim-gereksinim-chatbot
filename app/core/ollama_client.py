"""Tamamen lokal Ollama HTTP istemcisi (senkron + akis/streaming destekli)."""
from __future__ import annotations

import json
import time
import urllib.error
import urllib.request
from typing import Any, Iterator

from .models import DEFAULT_MODEL


class OllamaClient:
    def __init__(
        self,
        base_url: str = "http://127.0.0.1:11434",
        default_model: str = DEFAULT_MODEL,
        seed: int = 42,
        timeout: int = 600,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.default_model = default_model
        self.seed = seed
        self.timeout = timeout
        self._caps_cache: dict[str, list[str]] = {}

    def _get(self, path: str, timeout: int = 15) -> dict[str, Any]:
        with urllib.request.urlopen(self.base_url + path, timeout=timeout) as r:
            return json.loads(r.read().decode("utf-8"))

    def _post(self, path: str, payload: dict[str, Any], timeout: int | None = None) -> dict[str, Any]:
        req = urllib.request.Request(
            self.base_url + path,
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
        )
        try:
            with urllib.request.urlopen(req, timeout=timeout or self.timeout) as r:
                return json.loads(r.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", "replace")
            raise RuntimeError(f"Ollama HTTP {e.code} {path}: {body}") from None

    def is_alive(self) -> bool:
        try:
            self._get("/api/tags", timeout=5)
            return True
        except Exception:
            return False

    def list_models(self) -> list[str]:
        return [m["name"] for m in self._get("/api/tags").get("models", [])]

    def has_model(self, tag: str) -> bool:
        try:
            return tag in self.list_models()
        except Exception:
            return False

    def get_capabilities(self, model: str | None = None) -> list[str]:
        tag = model or self.default_model
        if tag not in self._caps_cache:
            try:
                info = self._post("/api/show", {"model": tag}, timeout=15)
                self._caps_cache[tag] = list(info.get("capabilities") or [])
            except Exception:
                self._caps_cache[tag] = []
        return self._caps_cache[tag]

    def _build_payload(
        self,
        messages: list[dict[str, str]],
        *,
        model: str | None = None,
        think: bool = False,
        fmt: dict[str, Any] | str | None = None,
        num_ctx: int = 8192,
        temperature: float = 0.0,
        num_predict: int | None = None,
        keep_alive: str = "30m",
        stream: bool = False,
    ) -> dict[str, Any]:
        tag = model or self.default_model
        options: dict[str, Any] = {
            "temperature": temperature,
            "seed": self.seed,
            "num_ctx": num_ctx,
        }
        if num_predict is not None:
            options["num_predict"] = num_predict
        payload: dict[str, Any] = {
            "model": tag,
            "messages": messages,
            "stream": stream,
            "options": options,
            "keep_alive": keep_alive,
        }
        if "thinking" in self.get_capabilities(tag):
            payload["think"] = think
        if fmt is not None:
            payload["format"] = fmt
        return payload

    def chat(
        self,
        messages: list[dict[str, str]],
        *,
        model: str | None = None,
        think: bool = False,
        fmt: dict[str, Any] | str | None = None,
        num_ctx: int = 8192,
        temperature: float = 0.0,
        num_predict: int | None = None,
        keep_alive: str = "30m",
    ) -> dict[str, Any]:
        payload = self._build_payload(
            messages,
            model=model,
            think=think,
            fmt=fmt,
            num_ctx=num_ctx,
            temperature=temperature,
            num_predict=num_predict,
            keep_alive=keep_alive,
            stream=False,
        )
        t0 = time.perf_counter()
        try:
            resp = self._post("/api/chat", payload)
        except RuntimeError as exc:
            # Ollama 0.40+ deterministik (temperature=0) dongu korumasinda HTTP 500 donebilir;
            # repeat_penalty ile tek bir kontrollu yeniden deneme yap.
            if "repeat limit" not in str(exc).lower():
                raise
            retry_payload = dict(payload)
            retry_opts = dict(payload["options"])
            retry_opts["repeat_penalty"] = 1.15
            retry_opts["temperature"] = max(float(retry_opts.get("temperature", 0.0)), 0.15)
            retry_payload["options"] = retry_opts
            resp = self._post("/api/chat", retry_payload)
        resp["_wall_s"] = time.perf_counter() - t0
        return resp

    def chat_stream(
        self,
        messages: list[dict[str, str]],
        *,
        model: str | None = None,
        think: bool = False,
        num_ctx: int = 8192,
        temperature: float = 0.0,
        num_predict: int | None = None,
        keep_alive: str = "30m",
    ) -> Iterator[str]:
        """Canli sohbet arayuzu icin parca parca (token stream) metin uretir."""
        payload = self._build_payload(
            messages,
            model=model,
            think=think,
            num_ctx=num_ctx,
            temperature=temperature,
            num_predict=num_predict,
            keep_alive=keep_alive,
            stream=True,
        )
        req = urllib.request.Request(
            self.base_url + "/api/chat",
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=self.timeout) as r:
            for raw_line in r:
                line = raw_line.decode("utf-8", "replace").strip()
                if not line:
                    continue
                chunk = json.loads(line)
                content = (chunk.get("message") or {}).get("content", "")
                if content:
                    yield content
                if chunk.get("done"):
                    break

    def warmup(self, model: str | None = None, num_ctx: int = 8192, keep_alive: str = "30m") -> bool:
        """Modeli VRAM'de sicak tutmak icin Ollama'nin sifir-token on-yukleme cagrisini yapar."""
        tag = model or self.default_model
        try:
            self._post(
                "/api/chat",
                {
                    "model": tag,
                    "messages": [],
                    "options": {"num_ctx": num_ctx},
                    "keep_alive": keep_alive,
                },
                timeout=60,
            )
            return True
        except Exception:
            return False

    def unload(self, model: str | None = None) -> None:
        tag = model or self.default_model
        try:
            self._post("/api/chat", {"model": tag, "messages": [], "keep_alive": 0}, timeout=30)
        except Exception:
            pass
