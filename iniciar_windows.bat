@echo off
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  py -3 -m venv .venv
  if errorlevel 1 (echo No se pudo crear el entorno virtual. & pause & exit /b 1)
)
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 (echo No se pudo instalar Flask. & pause & exit /b 1)
echo Abre http://127.0.0.1:5000 en tu navegador.
".venv\Scripts\python.exe" main.py
pause
