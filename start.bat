@echo off
:: 检查是否存在名为 desktop_venv 的虚拟环境文件夹
if not exist "desktop_venv" (
    echo 正在首次配置虚拟环境，请稍候...
    python -m venv desktop_venv
    
    :: 激活虚拟环境并安装 Flask
    call desktop_venv\Scripts\activate.bat
    pip install flask
) else (
    :: 如果已存在，直接激活
    call desktop_venv\Scripts\activate.bat
)

:: 在后台启动 Python 服务
start /min python app.py
exit