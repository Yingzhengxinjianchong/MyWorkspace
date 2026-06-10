import json
import os
import webbrowser
from flask import Flask, request, jsonify, send_from_directory

app = Flask(__name__)
DATA_FILE = 'data.json'

# 初始化数据文件
if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump({"tasks": [], "notes": []}, f)

def read_db():
    with open(DATA_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

def write_db(data):
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

# 路由：提供 HTML 页面
@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

# API：获取所有数据
@app.route('/api/data', methods=['GET'])
def get_data():
    return jsonify(read_db())

# API：保存数据
@app.route('/api/data', methods=['POST'])
def save_data():
    write_db(request.json)
    return jsonify({"status": "success"})

if __name__ == '__main__':
    # 自动在浏览器打开页面
    webbrowser.open('http://127.0.0.1:5000')
    app.run(port=5000)