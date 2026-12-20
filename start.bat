@echo off
chcp 65001 >nul
title Gereksinim Gorusmecisi (Lokal LLM)
echo ============================================================
echo   Yazilim Gereksinim Toplama ve Analiz Chatbotu (%100 Lokal)
echo ============================================================
echo.
echo [1/2] Ollama servisi kontrol ediliyor...
powershell -NoProfile -Command "try { Invoke-RestMethod http://127.0.0.1:11434/api/tags -TimeoutSec 2 | Out-Null; exit 0 } catch { exit 1 }"
if errorlevel 1 (
    echo Ollama baslatiliyor...
    start "" /B ollama serve >nul 2>&1
    timeout /t 3 /nobreak >nul
)
echo [2/2] Web uygulamasi baslatiliyor: http://127.0.0.1:8000
start "" http://127.0.0.1:8000
python run_app.py --host 127.0.0.1 --port 8000
pause
