@echo off
cd /d "%~dp0"
echo 正在安装依赖...
pip install Flask
echo 启动课程报名系统...
python app.py
pause