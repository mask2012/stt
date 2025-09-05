
## 如何使用

### 创建venv环境
python -m venv venv
在项目的根目录下新建了一个venv环境，最后一个venv是文件夹

### 手动激活
%cd%/venv/scripts/activate
%cd%​ 在 Windows 命令提示符 (CMD) 中表示当前工作目录的路径

### 安装依赖
pip install -r requirements.txt

### 运行
python start.py

### 测试cuda
python testcuda.py

### 第一次安装和运行结束后，可以用更快捷的命令的方式执行
在项目根目录下新建.vscode下边有一个tasks.json，就可以执行命令，命令为
call venv/Scripts/activate.bat && python start.py
意思就是进入这个venv环境，激活然后执行start.py

敲命令为 ctrl+shift+p  -> run task ->  Debug: Run Application - stt

