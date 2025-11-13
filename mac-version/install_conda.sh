#!/bin/bash

# PDF Reader App - Mac版本安装脚本 (Conda版本)

echo "========================================"
echo "  PDF Reader App - Mac版本安装 (Conda)"
echo "========================================"
echo ""

# 检查conda是否安装
if ! command -v conda &> /dev/null; then
    echo "❌ 错误: 未找到 conda"
    echo "请先安装 Anaconda 或 Miniconda"
    echo "下载地址: https://docs.conda.io/en/latest/miniconda.html"
    echo ""
    echo "或者使用 ./install.sh (使用Python venv，不需要conda)"
    exit 1
fi

echo "✓ conda 已安装: $(conda --version)"
echo ""

# 检查环境是否存在
if conda env list | grep -q "^read "; then
    echo "⚠️  conda环境 'read' 已存在"
    read -p "是否删除并重新创建? (y/n): " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        echo "删除旧环境..."
        conda env remove -n read -y
    else
        echo "使用现有环境"
    fi
fi

# 创建conda环境
if ! conda env list | grep -q "^read "; then
    echo "创建conda环境 'read' (Python 3.10)..."
    conda create -n read python=3.10 -y
    echo "✓ conda环境创建成功"
else
    echo "✓ conda环境已存在"
fi
echo ""

# 激活环境并安装依赖
echo "激活conda环境并安装依赖..."
eval "$(conda shell.bash hook)"
conda activate read

# 安装依赖
echo "安装Python依赖..."
pip install -r backend/requirements.txt
echo ""

# 检查.env文件
if [ ! -f "backend/.env" ]; then
    echo "⚠️  警告: backend/.env 文件不存在"
    echo "正在从示例文件创建..."

    if [ -f "backend/.env.example" ]; then
        cp backend/.env.example backend/.env
        echo "✓ 已创建 backend/.env 文件"
    fi
else
    echo "✓ backend/.env 文件已存在"
fi

echo ""
echo "========================================"
echo "  安装完成！"
echo "========================================"
echo ""
echo "下一步:"
echo "1. 激活conda环境: conda activate read"
echo "2. 启动应用: ./start_conda.sh"
echo ""
echo "或者直接运行: ./start_conda.sh (会自动激活环境)"
echo ""
