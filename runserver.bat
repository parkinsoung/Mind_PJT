@echo off
chcp 65001 >nul
echo ========================================
echo 명상과 운기 안내 프로그램 (MIND)
echo Django 서버 시작
echo ========================================
echo.

cd /d "%~dp0"

echo 프로젝트 디렉토리: %CD%
echo.

python manage.py runserver

pause
