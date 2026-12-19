@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
set SRC=I:\AI\qwen\prompt
set ENV21=D:\users\mrobo\comfyui21

rem 0) source images
if not exist "%SRC%\" (
  if not exist "I:\AI\qwen\prompt.zip" (echo [stop] I:\AI\qwen\prompt.zip not found & pause & exit /b 1)
  mkdir "%SRC%"
  tar -xf "I:\AI\qwen\prompt.zip" -C "%SRC%"
)

rem 1) stick figures + keypoints (once; skipped if poses.json exists)
if not exist poses.json (
  conda env list | findstr /b /c:"sticks " >nul || (
    call conda create -y -n sticks python=3.11
    call conda activate sticks
    pip install rtmlib onnxruntime opencv-python pillow
  )
  call conda activate sticks
  python make_sticks.py "%SRC%" --redo
  if errorlevel 1 (echo [stop] make_sticks.py failed & pause & exit /b 1)
)

rem 2) ComfyUI 2.1 - opens its own window if not running yet
call conda activate %ENV21%
curl -s -o nul http://127.0.0.1:8189/system_stats
if errorlevel 1 start "ComfyUI 2.1" cmd /k "call conda activate %ENV21% && cd /d I:\AI\ComfyUI_21 && python main.py --listen 127.0.0.1 --port 8189"
:wait
timeout /t 5 /nobreak >nul
curl -s -o nul http://127.0.0.1:8189/system_stats || goto wait

rem 3) generate (already-made images are skipped on rerun)
python qwen_local.py
echo.
echo Done. Send: out_21 folder, log_21.csv, poses_found.csv, poses.json
pause
