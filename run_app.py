"""Tek komutla lokal web uygulamasini baslatir: python run_app.py"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import uvicorn


def main() -> None:
    parser = argparse.ArgumentParser(description="Yazılım Gereksinim Toplama Görüşmecisi Web Sunucusu")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()
    print(f"Yerel arayuz aciliyor: http://{args.host}:{args.port}", flush=True)
    uvicorn.run("app.web.server:app", host=args.host, port=args.port, log_level="info")


if __name__ == "__main__":
    main()
