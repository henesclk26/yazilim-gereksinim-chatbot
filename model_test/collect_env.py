"""results/env.json: Ollama surumu, model digest'leri, GPU/RAM, ortam degiskenleri, ayarlar."""
import json
import os
import platform
import subprocess
from pathlib import Path

from common import MODELS, OLLAMA, RESULTS, SEED, _get, _post, resolve_models

OLLAMA_EXE = Path(os.environ.get("LOCALAPPDATA", "")) / "Programs/Ollama/ollama.exe"


def run(cmd):
    try:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=60).stdout.strip()
    except Exception as e:  # noqa: BLE001
        return f"hata: {e}"


def user_env(names):
    """Kullanici kapsamli ortam degiskenleri (taze kabukta os.environ bos olabilir)."""
    import winreg
    out = {}
    with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as k:
        for n in names:
            try:
                out[n] = winreg.QueryValueEx(k, n)[0]
            except FileNotFoundError:
                out[n] = None
    return out


def main():
    env = {
        "os": platform.platform(),
        "python": platform.python_version(),
        "ollama_version": _get("/api/version").get("version"),
        "gpu": run(["nvidia-smi", "--query-gpu=name,memory.total,driver_version",
                    "--format=csv,noheader"]),
        "ram": run(["powershell", "-NoProfile", "-Command",
                    "[math]::Round((Get-CimInstance Win32_ComputerSystem).TotalPhysicalMemory/1GB,1)"]) + " GB",
        "ollama_env_user_scope": user_env(("OLLAMA_MAX_LOADED_MODELS", "OLLAMA_FLASH_ATTENTION",
                                           "OLLAMA_KV_CACHE_TYPE")),
        "settings": {"seed": SEED, "temperature": 0, "think_conversation": False,
                     "num_ctx_tests": [8192, 16384]},
        "models": {},
    }
    installed = {m["name"]: m for m in _get("/api/tags").get("models", [])}
    resolved = resolve_models()
    for key, default_tag in MODELS.items():
        tag = resolved.get(key, default_tag)
        m = installed.get(tag)
        if not m:
            env["models"][key] = {"tag": tag, "installed": False}
            continue
        info = _post("/api/show", {"model": tag})
        env["models"][key] = {
            "tag": tag, "installed": True, "digest": m.get("digest"),
            "size_gb": round(m.get("size", 0) / 1e9, 2),
            "details": info.get("details"),
            "capabilities": info.get("capabilities"),
        }
    out = RESULTS / "env.json"
    out.write_text(json.dumps(env, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(env, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
