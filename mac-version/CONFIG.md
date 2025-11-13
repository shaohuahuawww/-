# API 配置说明

## 快速开始

1. 复制配置文件模板
```bash
cd backend
copy .env .env (如果.env不存在)
```

2. 编辑 `backend/.env` 文件，填入你的API密钥

3. 运行 `start.bat`

## 支持的LLM服务商

本应用支持任何兼容OpenAI API的服务，包括：

### 1. DeepSeek（推荐 ⭐）
**优点**: 速度快、质量好、价格低

```env
OPENAI_API_KEY=sk-你的DeepSeek密钥
OPENAI_BASE_URL=https://api.deepseek.com/v1
OPENAI_MODEL=deepseek-chat
```

**获取方式**: https://platform.deepseek.com/

### 2. 通义千问 (Qwen)
**优点**: 中文能力强

```env
OPENAI_API_KEY=sk-你的通义千问密钥
OPENAI_BASE_URL=https://dashscope.aliyuncs.com/compatible-mode/v1
OPENAI_MODEL=qwen-plus
```

**获取方式**: https://dashscope.aliyun.com/

### 3. OpenAI
**优点**: 老牌稳定

```env
OPENAI_API_KEY=sk-你的OpenAI密钥
OPENAI_BASE_URL=https://api.openai.com/v1
OPENAI_MODEL=gpt-3.5-turbo
```

**获取方式**: https://platform.openai.com/

### 4. 第三方代理服务
如果你使用第三方API代理，修改为对应的配置即可

```env
OPENAI_API_KEY=你的密钥
OPENAI_BASE_URL=你的API端点
OPENAI_MODEL=支持的模型名称
```

## 当前 `.env` 文件示例

```env
# OpenAI Compatible API Configuration (DeepSeek)
OPENAI_API_KEY=your-api-key-here
OPENAI_BASE_URL=https://api.openai.com/v1
OPENAI_MODEL=deepseek-chat

# Server Configuration
FLASK_PORT=5000
FLASK_DEBUG=True
```

## 注意事项

⚠️ **重要**:
- `.env` 文件包含敏感信息，**不要**提交到Git或分享给他人
- 如果使用Git，请确保 `.env` 已添加到 `.gitignore`
- 只分享 `.env.example` 文件作为配置模板

## 测试配置

配置完成后，运行应用并在浏览器访问：
```
http://localhost:5000/api/health
```

如果看到以下内容说明配置成功：
```json
{
  "status": "healthy",
  "llm_provider": "deepseek",
  "api_configured": true,
  "model": "deepseek-chat",
  "base_url": "https://api.deepseek.com/v1"
}
```

## 故障排除

### 问题: API调用失败
- 检查API密钥是否正确
- 检查BASE_URL是否正确
- 检查模型名称是否支持
- 查看后端控制台的错误日志

### 问题: 翻译超时
- 考虑使用机器翻译（速度更快）
- 选择更短的文本进行翻译
- 更换到响应更快的服务商

## 费用说明

各服务商定价不同，建议：
- **开发测试**: 使用免费额度或便宜的服务
- **生产使用**: 选择性价比高的DeepSeek或通义千问
- **预算充足**: 可以使用OpenAI的GPT-4

查看各家定价：
- DeepSeek: https://platform.deepseek.com/pricing
- 通义千问: https://help.aliyun.com/document_detail/2712582.html
- OpenAI: https://openai.com/pricing
