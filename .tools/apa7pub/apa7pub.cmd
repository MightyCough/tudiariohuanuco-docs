@echo off
rem Launcher: uses uv if present, otherwise a local .venv with plain Python + python-docx.
setlocal
set "D=%~dp0"
where uv >nul 2>nul && goto :withuv
if not exist "%D%.venv\Scripts\python.exe" (
  py -3 -m venv "%D%.venv" 2>nul || python -m venv "%D%.venv"
)
if not exist "%D%.venv\Scripts\python.exe" (
  echo Python 3.9+ not found. Install: winget install Python.Python.3.12
  exit /b 1
)
"%D%.venv\Scripts\python.exe" -c "import docx" 2>nul || "%D%.venv\Scripts\python.exe" -m pip install -q python-docx
set "PYTHONPATH=%D%"
"%D%.venv\Scripts\python.exe" -m apa7pub %*
exit /b %errorlevel%
:withuv
uv run --quiet --project "%D%." python -m apa7pub %*
exit /b %errorlevel%
