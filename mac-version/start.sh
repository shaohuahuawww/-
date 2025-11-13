#!/bin/bash

# PDF Reader App - Mac版本启动脚本

echo "========================================"
echo "  PDF Reader App - Mac版本"
echo "========================================"
echo ""

# 检查虚拟环境
if [ ! -d "venv" ]; then
    echo "❌ 错误: 虚拟环境不存在"
    echo "请先运行: ./install.sh"
    exit 1
fi

# 激活虚拟环境
echo "激活虚拟环境..."
source venv/bin/activate

# 检查.env文件
if [ ! -f "backend/.env" ]; then
    echo "⚠️  警告: backend/.env 文件不存在"
    echo "请创建配置文件或运行 ./install.sh"
    exit 1
fi

# 启动Flask应用
echo "启动应用..."
echo ""
echo "访问地址: http://localhost:5000"
echo "按 Ctrl+C 停止应用"
echo ""
echo "========================================"
echo ""

cd backend
python3 app.py
