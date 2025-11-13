# 英文文献阅读应用 | English Literature Reading App (Mac版本)

一个专为英文PDF文献阅读设计的Web应用，支持智能翻译功能。

An English literature reading application with PDF viewing capabilities and intelligent translation features.

## ✨ 主要功能 | Features

- 📄 **PDF阅读**: 支持拖拽上传，流畅的页面导航
- 🖱️ **文本选择**: 用鼠标选择任意文本进行翻译
- ⚡ **机器翻译**: 使用Google翻译，秒级响应
- 🤖 **LLM翻译**: 支持DeepSeek/Qwen等AI模型，翻译更准确自然
- 🌊 **流式输出**: LLM翻译实时显示，无需等待完整结果
- 📱 **响应式设计**: 支持桌面和移动设备
- 🎨 **现代化UI**: 分屏布局，左侧PDF，右侧翻译面板
- 🍎 **Mac优化**: 原生支持macOS系统

## Project Structure

```
pdf-reader-app-mac/
├── backend/
│   ├── app.py                # Flask backend server
│   ├── requirements.txt      # Python dependencies
│   └── .env                 # Your API configuration (create this)
├── frontend/
│   ├── templates/
│   │   └── index.html       # Main HTML page with split-screen UI
│   └── static/
│       ├── style.css        # Modern responsive styles
│       └── app.js          # Frontend JavaScript with streaming support
├── install.sh               # Mac安装脚本
├── start.sh                 # Mac启动脚本
├── CONFIG.md                # Detailed API configuration guide
├── 使用说明.md               # Chinese user manual
└── README.md                # This file
```

## 快速开始 | Quick Start (Mac)

### 方法一: 使用安装脚本（推荐）

1. **打开终端（Terminal）**
2. **进入项目目录**
   ```bash
   cd ~/Desktop/pdf-reader-app-mac
   ```

3. **赋予脚本执行权限**
   ```bash
   chmod +x install.sh start.sh
   ```

4. **运行安装脚本**
   ```bash
   ./install.sh
   ```

5. **配置API密钥**
   编辑 `backend/.env` 文件，填入你的API配置

6. **启动应用**
   ```bash
   ./start.sh
   ```

7. **打开浏览器访问**: http://localhost:5000

### 方法二: 手动安装

#### 1. 安装Python3 (如果还未安装)

macOS通常自带Python，但建议安装最新版本：

```bash
# 使用Homebrew安装（推荐）
brew install python3

# 或从官网下载安装
# https://www.python.org/downloads/macos/
```

#### 2. 创建虚拟环境（推荐）

```bash
python3 -m venv venv
source venv/bin/activate
```

#### 3. 安装依赖

```bash
pip3 install -r backend/requirements.txt
```

#### 4. 配置API密钥

在 `backend` 目录下创建 `.env` 文件：

```env
# OpenAI Compatible API Configuration
OPENAI_API_KEY=your-api-key-here
OPENAI_BASE_URL=https://api.openai.com/v1
OPENAI_MODEL=gpt-3.5-turbo

# Server Configuration
FLASK_PORT=5000
FLASK_DEBUG=True
```

**📖 详细配置说明请参考 [CONFIG.md](CONFIG.md)**，包含：
- DeepSeek配置（推荐，速度快）
- Qwen/通义千问配置
- OpenAI配置
- 第三方代理服务配置

#### 5. 启动应用

```bash
cd backend
python3 app.py
```

应用将在 http://localhost:5000 启动

## 使用方法 | Usage

1. 在浏览器中打开 http://localhost:5000
2. **拖拽或点击上传** PDF文件
3. 使用翻页按钮浏览PDF
4. **选择任意文本** 进行翻译
5. 点击 **"Machine Translate"** 获取快速翻译（~1秒）
6. 点击 **"LLM Translate"** 获取更准确的AI翻译（实时流式显示）

## API接口 | API Endpoints

- `GET /` - 主页面
- `POST /api/translate/machine` - 机器翻译
  - 请求: `{"text": "...", "source": "en", "target": "zh-CN"}`
  - 响应: `{"translation": "..."}`
- `POST /api/translate/llm` - LLM翻译（流式响应）
  - 请求: `{"text": "...", "source": "en", "target": "zh-CN"}`
  - 响应: 流式文本（实时显示）
- `GET /api/health` - 健康检查
  - 响应: API配置状态信息

## 技术栈 | Technology Stack

- **后端**: Flask (Python) + CORS
- **前端**: HTML5, CSS3, Vanilla JavaScript
- **PDF渲染**: PDF.js 3.11
- **机器翻译**: deep-translator (Google Translate)
- **LLM翻译**: OpenAI兼容API（流式响应）
  - 推荐: DeepSeek（快速、经济）
  - 支持: Qwen/通义千问、OpenAI等
- **环境**: Python虚拟环境

## Mac特定说明

### 权限问题

如果遇到"Permission denied"错误，执行：
```bash
chmod +x install.sh start.sh
```

### Python版本

建议使用Python 3.8或更高版本：
```bash
python3 --version
```

### 安装Homebrew（如果需要）

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

### 退出虚拟环境

```bash
deactivate
```

## 常见问题 | Troubleshooting

### 无法选择PDF中的文本

**解决方案**: 确保PDF完全加载后再选择文本。如果仍无法选择，尝试刷新页面。

### LLM翻译速度慢或超时

**解决方案**:
1. 使用**机器翻译**获取即时结果（~1秒）
2. 选择较短的文本段落
3. 切换到更快的LLM服务商（推荐DeepSeek）
4. 检查网络连接
5. 检查 `.env` 中的API配置

### 翻译API错误

**解决方案**:
1. 检查 `.env` 文件中的API密钥是否正确
2. 确认 `OPENAI_BASE_URL` 与服务商匹配
3. 确认 `OPENAI_MODEL` 模型名称正确
4. 访问 `http://localhost:5000/api/health` 检查配置状态
5. 参考 [CONFIG.md](CONFIG.md) 获取详细配置指南

### PDF.js worker无法加载

**解决方案**: 确保网络连接正常，PDF.js库从CDN加载 (cdnjs.cloudflare.com)

### 拖拽功能不工作

**解决方案**:
1. 确保拖拽的是有效的PDF文件
2. 尝试点击上传区域手动选择文件
3. 打开浏览器控制台（F12/⌘+Option+I）查看错误信息

### 端口被占用

如果5000端口被占用，修改 `backend/.env` 中的 `FLASK_PORT`：
```env
FLASK_PORT=5001
```

## License

MIT License
