import requests
import os
import time
from dotenv import load_dotenv

load_dotenv()

class EmailSummarizer:
    def __init__(self):
        self.api_key = os.getenv('OPENROUTER_API_KEY')
        self.base_url = "https://openrouter.ai/api/v1/chat/completions"
    
    def summarize_email(self, email_content):
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "http://localhost:5000",
            "X-Title": "Email Summarizer"
        }
        
        # Try working free models
        models = [
            "meta-llama/llama-3.2-3b-instruct:free",
            "google/gemma-2-9b-it:free",
            "microsoft/phi-3-medium-128k-instruct:free",
            "meta-llama/llama-3.1-8b-instruct:free"
        ]
        
        for model in models:
            data = {
                "model": model,
                "messages": [
                    {
                        "role": "user",
                        "content": f"Summarize this email in 2-3 sentences:\n\n{email_content[:500]}"
                    }
                ]
            }
            
            try:
                response = requests.post(self.base_url, headers=headers, json=data)
                if response.status_code == 200:
                    return response.json()['choices'][0]['message']['content']
                elif response.status_code == 429:
                    time.sleep(2)  # Wait 2 seconds for rate limit
                    continue  # Try next model
                elif response.status_code == 401:
                    continue  # Try next model
                else:
                    response.raise_for_status()
            except Exception as e:
                if "429" in str(e) or "401" in str(e) or "404" in str(e):
                    time.sleep(1)
                    continue  # Try next model
                continue  # Skip this model and try next
        
        # If all AI models fail, create a better extractive summary
        import re
        
        # Clean the content
        content = re.sub(r'<[^>]+>', '', email_content)  # Remove HTML tags
        content = re.sub(r'http[s]?://\S+', '[URL]', content)  # Replace URLs
        content = re.sub(r'\s+', ' ', content).strip()  # Clean whitespace
        
        # Extract key sentences (first few meaningful sentences)
        sentences = re.split(r'[.!?]+', content)
        key_sentences = [s.strip() for s in sentences if len(s.strip()) > 15 and not s.strip().startswith('>')]
        
        if len(key_sentences) >= 2:
            return f"{key_sentences[0]}. {key_sentences[1]}."
        elif len(key_sentences) == 1:
            return f"{key_sentences[0]}."
        else:
            # Extract first meaningful line
            lines = content.split('\n')
            meaningful_lines = [line.strip() for line in lines if len(line.strip()) > 20]
            if meaningful_lines:
                return f"{meaningful_lines[0][:200]}..."
            else:
                return "This email contains important information that requires your attention."