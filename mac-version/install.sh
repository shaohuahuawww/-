#!/bin/bash

# PDF Reader App - Mac版本安装脚本

echo "========================================"
echo "  PDF Reader App - Mac版本安装"
echo "========================================"
echo ""

# 检查Python是否安装
if ! command -v python3 &> /dev/null; then
    echo "❌ 错误: 未找到 Python3"
    echo "请先安装 Python3: https://www.python.org/downloads/"
    exit 1
fi

echo "✓ Python3 已安装: $(python3 --version)"
echo ""

# 检查pip是否安装
if ! command -v pip3 &> /dev/null; then
    echo "❌ 错误: 未找到 pip3"
    echo "请先安装 pip3"
    exit 1
fi

echo "✓ pip3 已安装: $(pip3 --version)"
echo ""

# 创建虚拟环境（可选，但推荐）
echo "创建虚拟环境..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "✓ 虚拟环境创建成功"
else
    echo "✓ 虚拟环境已存在"
fi
echo ""

# 激活虚拟环境
echo "激活虚拟环境..."
source venv/bin/activate
echo "✓ 虚拟环境已激活"
echo ""

# 安装依赖
echo "安装Python依赖..."
pip3 install -r backend/requirements.txt
echo ""

# 检查.env文件
if [ ! -f "backend/.env" ]; then
    echo "⚠️  警告: backend/.env 文件不存在"
    echo "请创建 backend/.env 文件并配置API密钥"
    echo "参考 CONFIG.md 文件进行配置"
    echo ""

    # 创建示例.env文件
    cat > backend/.env << 'EOF'
# OpenAI Compatible API Configuration
OPENAI_API_KEY=your-api-key-here
OPENAI_BASE_URL=https://api.openai.com/v1
OPENAI_MODEL=gpt-3.5-turbo

# Server Configuration
FLASK_PORT=5000
FLASK_DEBUG=True
EOF
    echo "✓ 已创建示例配置文件 backend/.env"
    echo "请编辑此文件并填入你的API密钥"
else
    echo "✓ backend/.env 文件已存在"
fi

echo ""
echo "========================================"
echo "  安装完成！"
echo "========================================"
echo ""
echo "下一步:"
echo "1. 编辑 backend/.env 文件，配置你的API密钥"
echo "2. 运行 ./start.sh 启动应用"
echo ""
