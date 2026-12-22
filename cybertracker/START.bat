@echo off
chcp 65001 >nul
title CyberTracker
cd /d "%~dp0"
python app.py
pause
