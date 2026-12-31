@echo off
setlocal
cd /d "%~dp0"
set "PATH=%CD%\.env314\Library\bin;%CD%\.env314;%PATH%"
if not exist ".env314\python.exe" call setup.bat
if not exist ".env314\python.exe" exit /b 1
if not exist ".local\pack\Scripts\python.exe" (
  ".env314\python.exe" -m venv ".local\pack" || exit /b 1
)
".local\pack\Scripts\python.exe" -m pip install --disable-pip-version-check pyinstaller==6.22.3 || exit /b 1
".local\pack\Scripts\python.exe" -B build_schulmann.py || exit /b 1
echo Ready: dist\NewYearEvePremiere - Schulmann edition.exe
