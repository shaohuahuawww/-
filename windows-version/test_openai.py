from openai import OpenAI
import os
import sys

sys.path.insert(0, 'backend')
from dotenv import load_dotenv

load_dotenv('backend/.env')

api_key = os.getenv('OPENAI_API_KEY')
base_url = os.getenv('OPENAI_BASE_URL')

print(f'API Key: {api_key[:20]}...')
print(f'Base URL: {base_url}')

try:
    client = OpenAI(
        api_key=api_key,
        base_url=base_url
    )
    print('✅ OpenAI client initialized successfully!')
    print(f'Client: {client}')
except Exception as e:
    print(f'❌ Error: {e}')
    import traceback
    traceback.print_exc()
