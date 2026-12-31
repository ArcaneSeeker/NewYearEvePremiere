@echo off
setlocal
cd /d "%~dp0"
if exist ".env314\python.exe" goto verify
set "CONDA_BIN=%CONDA_EXE%"
if not defined CONDA_BIN for %%C in (conda.exe) do set "CONDA_BIN=%%~$PATH:C"
for %%D in ("%USERPROFILE%\miniconda3" "%USERPROFILE%\anaconda3" "%ProgramData%\miniconda3" "%ProgramData%\anaconda3" "%USERPROFILE%\miniforge3") do (
  if not defined CONDA_BIN if exist "%%~D\Scripts\conda.exe" set "CONDA_BIN=%%~D\Scripts\conda.exe"
)
if not defined CONDA_BIN (
  echo Install Miniconda and run setup.bat from Anaconda Prompt.
  goto fail
)
"%CONDA_BIN%" create --prefix "%CD%\.env314" python=3.14 -y
if errorlevel 1 goto fail
:verify
".env314\python.exe" -c "import sys, http.server, ctypes, webbrowser; print(sys.version); sys.exit(sys.version_info[:2] != (3,14))"
if errorlevel 1 goto fail
if not exist "media\audio\winter.header" echo Extract the media folder next to app.py before starting.
echo Environment ready. Run start.cmd to launch.
exit /b 0
:fail
echo Setup failed. Check Conda and Python 3.14.
pause
exit /b 1
