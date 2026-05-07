@echo off
setlocal
cd /d "%~dp0\.."
python main.py --mode interactive
pause
