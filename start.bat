@echo off
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" py -m venv .venv
set "PY=.venv\Scripts\python.exe"
"%PY%" -m pip install --disable-pip-version-check -q -r requirements.txt || goto error
"%PY%" manage.py migrate --noinput || goto error
"%PY%" manage.py import_data || goto error
echo http://127.0.0.1:8000/
"%PY%" manage.py runserver
exit /b
:error
pause
exit /b 1
