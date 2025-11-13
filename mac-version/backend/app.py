from flask import Flask, request, jsonify, send_from_directory, Response, stream_with_context
from flask_cors import CORS
from deep_translator import GoogleTranslator
from openai import OpenAI
import os
from dotenv import load_dotenv
import logging

# Load environment variables
load_dotenv()

app = Flask(__name__, static_folder='../frontend', template_folder='../frontend/templates')
CORS(app)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Configuration
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
OPENAI_BASE_URL = os.getenv('OPENAI_BASE_URL', 'https://api.openai.com/v1')
OPENAI_MODEL = os.getenv('OPENAI_MODEL', 'gpt-3.5-turbo')

# Initialize OpenAI client with timeout
client = None
if OPENAI_API_KEY:
    from openai import OpenAI
    import httpx

    # Create httpx client with 60 second timeout
    http_client = httpx.Client(timeout=60.0)

    client = OpenAI(
        api_key=OPENAI_API_KEY,
        base_url=OPENAI_BASE_URL,
        http_client=http_client
    )


@app.route('/')
def index():
    """Serve the main page"""
    return send_from_directory('../frontend/templates', 'index.html')


@app.route('/static/<path:filename>')
def serve_static(filename):
    """Serve static files"""
    return send_from_directory('../frontend/static', filename)


@app.route('/api/translate/machine', methods=['POST'])
def machine_translate():
    """
    Machine translation endpoint using Google Translate
    Request: {"text": "text to translate", "source": "en", "target": "zh-CN"}
    Response: {"translation": "translated text", "method": "machine"}
    """
    try:
        data = request.json
        text = data.get('text', '').strip()
        source_lang = data.get('source', 'en')
        target_lang = data.get('target', 'zh-CN')

        if not text:
            return jsonify({'error': 'Text is required'}), 400

        # Use Google Translator
        translator = GoogleTranslator(source=source_lang, target=target_lang)
        translation = translator.translate(text)

        logger.info(f"Machine translation: {text[:50]}... -> {translation[:50]}...")

        return jsonify({
            'translation': translation,
            'method': 'machine',
            'source_lang': source_lang,
            'target_lang': target_lang
        })

    except Exception as e:
        logger.error(f"Machine translation error: {str(e)}")
        return jsonify({'error': f'Translation failed: {str(e)}'}), 500


@app.route('/api/translate/llm', methods=['POST'])
def llm_translate():
    """
    LLM translation endpoint using Qwen
    Request: {"text": "text to translate", "source": "en", "target": "zh-CN", "context": "optional context"}
    Response: {"translation": "translated text", "method": "llm"}
    """
    try:
        data = request.json
        text = data.get('text', '').strip()
        source_lang = data.get('source', 'en')
        target_lang = data.get('target', 'zh-CN')
        context = data.get('context', '')

        if not text:
            return jsonify({'error': 'Text is required'}), 400

        if not client:
            return jsonify({'error': 'API key not configured'}), 500

        # Determine target language name
        lang_map = {
            'zh-CN': '简体中文',
            'zh-TW': '繁体中文',
            'en': 'English',
            'es': 'Spanish',
            'fr': 'French',
            'de': 'German',
            'ja': 'Japanese',
            'ko': 'Korean'
        }
        target_lang_name = lang_map.get(target_lang, target_lang)

        # Build ultra-concise prompt
        if context:
            prompt = f"翻译成中文，上下文：{context}\n\n{text}"
        else:
            prompt = f"翻译：{text}"

        # Calculate tighter max_tokens for faster response (1.5x input)
        estimated_tokens = int(len(text.split()) * 1.5 + 30)
        max_tokens = min(max(estimated_tokens, 50), 500)  # Between 50-500

        # Use streaming for instant response (feels much faster!)
        def generate():
            try:
                stream = client.chat.completions.create(
                    model=OPENAI_MODEL,
                    messages=[
                        {"role": "system", "content": "翻译"},
                        {"role": "user", "content": prompt}
                    ],
                    temperature=0.05,  # Very low for speed
                    max_tokens=max_tokens,
                    stream=True  # Enable streaming - words appear instantly!
                )

                for chunk in stream:
                    if chunk.choices[0].delta.content:
                        yield chunk.choices[0].delta.content

            except Exception as e:
                yield f"\n\n[错误: {str(e)}]"

        logger.info(f"Streaming LLM translation for: {text[:50]}...")
        return Response(stream_with_context(generate()), mimetype='text/plain; charset=utf-8')

    except Exception as e:
        error_msg = str(e)
        logger.error(f"LLM translation error: {error_msg}")

        # Provide more specific error messages
        if 'timeout' in error_msg.lower() or 'timed out' in error_msg.lower():
            return jsonify({
                'error': '请求超时（20秒），API响应太慢',
                'suggestion': '建议：1)使用机器翻译 2)选择更短的文本 3)稍后重试'
            }), 504
        elif 'connection' in error_msg.lower():
            return jsonify({
                'error': '无法连接到API服务器',
                'suggestion': '请检查网络连接或API配置'
            }), 503
        else:
            return jsonify({'error': f'{error_msg}'}), 500


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'llm_provider': 'deepseek',
        'api_configured': bool(client),
        'model': OPENAI_MODEL,
        'base_url': OPENAI_BASE_URL
    })


if __name__ == '__main__':
    port = int(os.getenv('FLASK_PORT', 5000))
    debug = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'

    logger.info(f"Starting PDF Reader App on port {port}")
    logger.info(f"LLM Provider: DeepSeek via OpenAI Compatible API")
    logger.info(f"Base URL: {OPENAI_BASE_URL}")
    logger.info(f"Model: {OPENAI_MODEL}")

    app.run(host='0.0.0.0', port=port, debug=debug)
