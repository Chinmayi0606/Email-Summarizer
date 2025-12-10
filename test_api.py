import requests
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv('OPENROUTER_API_KEY')
print(f"Testing API key: {api_key[:20]}...")

headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}

data = {
    "model": "meta-llama/llama-3.2-3b-instruct:free",
    "messages": [
        {
            "role": "user",
            "content": "Hello, can you summarize this: This is a test email about meeting tomorrow."
        }
    ]
}

try:
    response = requests.post("https://openrouter.ai/api/v1/chat/completions", headers=headers, json=data)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.text[:200]}...")
    
    if response.status_code == 200:
        print("✅ API key is working!")
    else:
        print("❌ API key has issues")
        
except Exception as e:
    print(f"Error: {e}")