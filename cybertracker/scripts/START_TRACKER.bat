@echo off
rem CyberTracker - запуск трекера прогресса
rem Запуск: двойной клик или из автозагрузки Windows
setlocal
set CT_PASSWORD=CyberTracker2026
set PORT=8010
cd /d "%~dp0.."
start "" /min python app.py
echo CyberTracker запущен на http://100.126.251.108:8010
timeout /t 3 >nul