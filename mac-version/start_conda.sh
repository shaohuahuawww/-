#!/bin/bash

# PDF Reader App - Mac版本启动脚本 (Conda版本)

echo "========================================"
echo "  PDF Reader App - Mac版本 (Conda)"
echo "========================================"
echo ""

# 检查conda是否安装
if ! command -v conda &> /dev/null; then
    echo "❌ 错误: 未找到 conda"
    echo "请使用 ./start.sh 或先安装conda"
    exit 1
fi

# 检查conda环境是否存在
if ! conda env list | grep -q "^read "; then
    echo "❌ 错误: conda环境 'read' 不存在"
    echo "请先运行: ./install_conda.sh"
    exit 1
fi

# 检查.env文件
if [ ! -f "backend/.env" ]; then
    echo "⚠️  警告: backend/.env 文件不存在"
    echo "请创建配置文件或运行 ./install_conda.sh"
    exit 1
fi

# 激活conda环境
echo "激活conda环境 'read'..."
eval "$(conda shell.bash hook)"
conda activate read

# 启动Flask应用
echo "启动应用..."
echo ""
echo "访问地址: http://localhost:5000"
echo "按 Ctrl+C 停止应用"
echo ""
echo "当前conda环境: $(conda info --envs | grep '*' | awk '{print $1}')"
echo "========================================"
echo ""

cd backend
python app.py
