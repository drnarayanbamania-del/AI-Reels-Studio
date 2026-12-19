@echo off
cd /d "%~dp0"
where python >nul 2>nul || (echo Install Python 3.10-3.12 and enable PATH.& pause & exit /b 1)
where ffmpeg >nul 2>nul || echo WARNING: FFmpeg missing from PATH.
python -m venv .venv
call .venv\Scripts\activate.bat
python -m pip install --upgrade pip
pip install -r requirements.txt
if errorlevel 1 (echo Install failed.& pause & exit /b 1)
for %%D in (Raw References Brand Output Output\Videos Analysis Analysis\references Analysis\transcripts Scripts) do if not exist "%%D" mkdir "%%D"
echo Done. Activate with .venv\Scripts\activate
pause
