#!/bin/sh
# Точка входа для Botkeep и любого Linux-хостинга.
# Botkeep поднимает Python-приложение и даёт порт в $PORT.
cd "$(dirname "$0")"
exec python3 app.py
