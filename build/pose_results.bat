@echo off
chcp 65001 >nul
cd /d "%~dp0"
call conda activate sticks
python pose_results.py out_21
echo.
echo Done. Send poses_out.json
pause
