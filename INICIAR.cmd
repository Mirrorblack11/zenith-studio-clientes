@echo off
setlocal
cd /d "%~dp0"
set PYTHONUTF8=1
where py.exe >nul 2>&1
if not errorlevel 1 (
  py -3 -B studio.py
) else if exist "%USERPROFILE%\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe" (
  "%USERPROFILE%\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe" -B studio.py
) else (
  python -B studio.py
)
if errorlevel 1 echo Revisa el aviso anterior. Recomendado Python 3.12 desde python.org.
pause
