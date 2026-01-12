@echo off
chcp 65001 >nul
echo ========================================
echo 명상과 운기 안내 프로그램 (MIND)
echo Django Admin 페이지 실행
echo ========================================
echo.

cd /d "%~dp0"

echo 프로젝트 디렉토리: %CD%
echo.
echo 서버를 시작하고 Admin 페이지를 엽니다...
echo.
echo Admin URL: http://127.0.0.1:8000/admin
echo.
echo 서버를 중지하려면 이 창에서 Ctrl+C를 누르세요.
echo.

REM 서버를 별도 창에서 시작
start "Django Server" cmd /k "python manage.py runserver"

REM 서버가 시작될 때까지 대기
echo 서버가 시작되는 것을 기다리는 중...
timeout /t 5 /nobreak >nul

REM Admin 페이지를 기본 브라우저에서 열기
echo Admin 페이지를 엽니다...
start http://127.0.0.1:8000/admin

echo.
echo ========================================
echo 서버가 별도 창에서 실행 중입니다.
echo Admin 페이지가 브라우저에서 열렸습니다.
echo.
echo 서버 창을 닫으면 서버가 중지됩니다.
echo ========================================
echo.

pause
