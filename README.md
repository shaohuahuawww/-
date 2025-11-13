# 英文文献阅读应用 | PDF Reader App with Translation

一个专为英文PDF文献阅读设计的Web应用，支持智能翻译功能。同时提供Mac和Windows版本。

A web application designed for reading English PDF documents with intelligent translation features. Available for both Mac and Windows.

## ✨ 主要功能 | Features

- 📄 **PDF阅读** - 支持拖拽上传，流畅的页面导航
- 🖱️ **文本选择** - 用鼠标选择任意文本进行翻译
- ⚡ **机器翻译** - 使用Google翻译，秒级响应
- 🤖 **LLM翻译** - 支持DeepSeek/Qwen等AI模型，翻译更准确自然
- 🌊 **流式输出** - LLM翻译实时显示，无需等待完整结果
- 📱 **响应式设计** - 支持桌面和移动设备
- 🎨 **现代化UI** - 分屏布局，左侧PDF，右侧翻译面板
- 💻 **跨平台** - 同时支持macOS和Windows

## 📁 项目结构

```
pdf-reader-app-github/
├── mac-version/          # macOS版本
│   ├── backend/
│   ├── frontend/
│   ├── install.sh        # Mac安装脚本
│   ├── install_conda.sh  # Mac Conda版安装脚本
│   ├── start.sh          # Mac启动脚本
│   ├── start_conda.sh    # Mac Conda版启动脚本
│   └── README.md
│
├── windows-version/      # Windows版本
│   ├── backend/
│   ├── frontend/
│   ├── install.bat       # Windows安装脚本
│   ├── start.bat         # Windows启动脚本
│   └── README.md
│
└── README.md            # 本文件
```

## 🚀 快速开始

### macOS版本

```bash
cd mac-version

# 方法1: 使用venv（推荐）
chmod +x install.sh start.sh
./install.sh
./start.sh

# 方法2: 使用conda
chmod +x install_conda.sh start_conda.sh
./install_conda.sh
./start_conda.sh
```

访问：http://localhost:5001

### Windows版本

```bash
cd windows-version

# 双击运行
install.bat    # 安装依赖
start.bat      # 启动应用
```

访问：http://localhost:5000

## ⚙️ 配置API

使用前需要配置LLM API密钥：

1. 进入对应版本的 `backend` 目录
2. 复制 `.env.example` 为 `.env`
3. 编辑 `.env` 文件，填入API配置：

```env
OPENAI_API_KEY=your-api-key-here
OPENAI_BASE_URL=https://api.openai.com/v1
OPENAI_MODEL=gpt-3.5-turbo
```

### 推荐的LLM服务商

#### DeepSeek（推荐）
- 速度快、质量好、价格低
- 获取API密钥：https://platform.deepseek.com/

```env
OPENAI_API_KEY=sk-your-deepseek-key
OPENAI_BASE_URL=https://api.deepseek.com/v1
OPENAI_MODEL=deepseek-chat
```

#### 通义千问
- 中文能力强
- 获取API密钥：https://dashscope.aliyun.com/

```env
OPENAI_API_KEY=sk-your-qwen-key
OPENAI_BASE_URL=https://dashscope.aliyuncs.com/compatible-mode/v1
OPENAI_MODEL=qwen-plus
```

#### OpenAI
```env
OPENAI_API_KEY=sk-your-openai-key
OPENAI_BASE_URL=https://api.openai.com/v1
OPENAI_MODEL=gpt-3.5-turbo
```

详细配置说明请参考各版本目录下的 `CONFIG.md` 文件。

## 📖 使用方法

1. 打开浏览器访问应用地址
2. 拖拽或点击上传PDF文件
3. 使用翻页按钮浏览PDF
4. 选择任意文本进行翻译
5. 点击"Machine Translate"获取快速翻译（~1秒）
6. 点击"LLM Translate"获取AI智能翻译（实时流式显示）

### 翻译功能对比

| 场景 | 机器翻译 | LLM翻译 |
|------|---------|---------|
| 快速浏览 | ✅ 推荐 | ⚠️ 较慢 |
| 专业术语 | ⚠️ 一般 | ✅ 更准确 |
| 长段落 | ✅ 快速 | ⚠️ 按需使用 |
| 学术理解 | ✅ 够用 | ✅ 更好 |

## 🛠️ 技术栈

- **后端**: Flask (Python) + CORS
- **前端**: HTML5, CSS3, Vanilla JavaScript
- **PDF渲染**: PDF.js 3.11
- **机器翻译**: deep-translator (Google Translate)
- **LLM翻译**: OpenAI兼容API（流式响应）
- **环境管理**: Python venv / Conda

## 📋 系统要求

### macOS
- macOS 10.14 或更高版本
- Python 3.8+
- 网络连接

### Windows
- Windows 10 或更高版本
- Python 3.8+
- 网络连接

## 🔧 故障排除

### 端口被占用

**Mac**: 默认使用5001端口（避免与AirPlay冲突）
**Windows**: 默认使用5000端口

修改端口：编辑 `backend/.env` 中的 `FLASK_PORT`

### API连接失败

1. 检查 `.env` 文件中的API密钥是否正确
2. 确认网络连接正常
3. 访问健康检查接口：`http://localhost:端口/api/health`

### 翻译超时

1. 优先使用机器翻译
2. 选择较短的文本段落
3. 检查API服务商状态
4. 更换到更快的服务商

更多问题请查看各版本目录下的详细文档。

## 📄 许可证

MIT License

## 👤 作者

shaohuahua

## 🔗 相关链接

- [DeepSeek API](https://platform.deepseek.com/)
- [通义千问 API](https://dashscope.aliyun.com/)
- [PDF.js](https://mozilla.github.io/pdf.js/)

---

如有问题或建议，欢迎提issue！
