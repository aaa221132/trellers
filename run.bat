@echo off
chcp 65001 >nul
title Treller Server

start chrome.exe "http://127.0.0.1:8000"

python manage.py runserver