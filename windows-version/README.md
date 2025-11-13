# 英文文献阅读应用 | English Literature Reading App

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

## Project Structure

```
pdf-reader-app/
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
├── start.bat                # Windows quick-start script
├── CONFIG.md                # Detailed API configuration guide
├── 使用说明.md               # Chinese user manual
└── README.md                # This file
```

## Setup Instructions

### 1. Create Virtual Environment (Optional but Recommended)

```bash
conda create -n read python=3.10
conda activate read
```

### 2. Install Python Dependencies

```bash
cd backend
pip install -r requirements.txt
```

### 3. Configure API Keys

Create a `.env` file in the `backend` directory and configure your LLM API:

```env
# OpenAI Compatible API Configuration
OPENAI_API_KEY=your-api-key-here
OPENAI_BASE_URL=https://api.deepseek.com/v1
OPENAI_MODEL=deepseek-chat

# Server Configuration
FLASK_PORT=5000
FLASK_DEBUG=True
```

**📖 For detailed API setup instructions**, see [CONFIG.md](CONFIG.md) which includes:
- DeepSeek configuration (recommended for speed)
- Qwen/Tongyi configuration
- OpenAI configuration
- Third-party proxy services
- Troubleshooting tips

### 4. Run the Application

**Windows**: Double-click `start.bat`

**Or manually**:
```bash
cd backend
python app.py
```

The application will start on http://localhost:5000

### 5. Usage

1. Open your browser and go to http://localhost:5000
2. **Drag & drop** a PDF file onto the drop zone (or click to browse)
3. Navigate through pages using the Previous/Next buttons
4. **Select any text** with your mouse by dragging
5. Click **"Machine Translate"** for instant Google translation (fast, ~1 second)
6. Click **"LLM Translate"** for more accurate, context-aware translation with streaming output
7. Watch the translation appear in real-time as the LLM generates it

## API Endpoints

- `GET /` - Main application page
- `POST /api/translate/machine` - Machine translation (Google Translate)
  - Request: `{"text": "...", "source": "en", "target": "zh-CN"}`
  - Response: `{"translation": "..."}`
- `POST /api/translate/llm` - LLM translation with **streaming response**
  - Request: `{"text": "...", "source": "en", "target": "zh-CN"}`
  - Response: Streaming plain text (appears in real-time)
- `GET /api/health` - Health check endpoint
  - Response: Shows API configuration status and LLM provider info

## Technology Stack

- **Backend**: Flask (Python) with CORS support
- **Frontend**: HTML5, CSS3 (Flexbox), Vanilla JavaScript
- **PDF Rendering**: PDF.js 3.11 with text layer support
- **Machine Translation**: deep-translator (Google Translate, ~1s response)
- **LLM Translation**: OpenAI-compatible API with streaming support
  - Recommended: DeepSeek (fast, cost-effective)
  - Also supports: Qwen/Tongyi, OpenAI, and third-party proxies
- **Streaming**: Server-Sent Events for real-time translation display
- **Environment Management**: Conda virtual environments

## Troubleshooting

### Cannot select text from PDF

**Solution**: Make sure the PDF has loaded completely. The text layer is rendered after the PDF canvas. If selection still doesn't work, try refreshing the page.

### LLM translation is slow or times out

**Solutions**:
1. Use **Machine Translate** instead for instant results (~1 second)
2. Select shorter text passages for LLM translation
3. Switch to a faster LLM provider (DeepSeek recommended)
4. Check your internet connection
5. Verify API credentials in `.env` are correct

**Note**: With streaming enabled, translations should start appearing within 1-2 seconds even if the full response takes longer.

### Translation API errors

**Solutions**:
1. Check your `.env` file to ensure the API key is correct
2. Verify the `OPENAI_BASE_URL` matches your provider
3. Confirm the `OPENAI_MODEL` name is supported by your provider
4. Visit `http://localhost:5000/api/health` to check API configuration status
5. See [CONFIG.md](CONFIG.md) for provider-specific setup instructions

### PDF.js worker not loading

**Solution**: Make sure you have internet connection as the PDF.js library is loaded from CDN (cdnjs.cloudflare.com).

### Drag & drop not working

**Solution**:
1. Make sure you're dropping a valid PDF file (not other file types)
2. Try clicking the drop zone and selecting the file manually
3. Check browser console (F12) for any error messages

### CORS errors

**Solution**: The backend is configured with CORS support. Make sure the Flask server is running on port 5000 and you're accessing the frontend through http://localhost:5000 (not opening HTML files directly).

## License

MIT License
