@echo off
chcp 65001 >nul
echo ========================================
echo 명상과 운기 안내 프로그램 (MIND)
echo Django 서버 시작 (백그라운드)
echo ========================================
echo.

cd /d "%~dp0"

echo 프로젝트 디렉토리: %CD%
echo.
echo 서버가 시작되었습니다.
echo 웹 브라우저에서 http://127.0.0.1:8000 으로 접속하세요.
echo.
echo 서버를 중지하려면 이 창을 닫으세요.
echo.

start "Django Server" python manage.py runserver
