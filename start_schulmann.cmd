@echo off
setlocal
cd /d "%~dp0"
if not exist ".env314\python.exe" (
  call setup.bat
  if errorlevel 1 exit /b 1
)
".env314\python.exe" -B -X utf8 schulmann.py
if errorlevel 1 pause
