@echo off
echo 正在安装依赖...
pip install -r requirements.txt

echo.
echo 启动 Flask JWT 认证系统...
echo 访问地址: http://localhost:5000
echo.
python app.py

pause