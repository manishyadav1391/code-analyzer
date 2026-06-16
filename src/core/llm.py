import requests
import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

import time

def call_llm(prompt: str) -> str:
    for i in range(3):
        result = _call_llm_internal(prompt)
        
        if isinstance(result, dict) and "error" in result:
            time.sleep(2 * (i + 1))
            continue
        
        return result
    
    return {"error": "LLM failed"}

def _call_llm_internal(prompt: str) -> str:
    url = "https://api.groq.com/openai/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "llama-3.3-70b-versatile", 
        "messages": [
            {"role": "system", "content": "Return ONLY valid JSON."},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.2
    }

    try:
        response = requests.post(url, headers=headers, json=data)
        result = response.json()

       
        print("LLM RESPONSE:", result)

        
        if "choices" not in result:
            return {
                "error": "LLM API failed",
                "details": result
            }

        content = result["choices"][0]["message"]["content"]
        if isinstance(content, str):
            import re
            
            # 1. Try to extract from markdown code blocks
            json_match = re.search(r'```(?:json)?\s*(\{.*?\})\s*```', content, re.DOTALL)
            if json_match:
                content = json_match.group(1)
            else:
                # 2. Try to find the first { and last }
                start = content.find('{')
                end = content.rfind('}')
                if start != -1 and end != -1:
                    content = content[start:end+1]
            
            content = content.strip()
            
        return content

    except Exception as e:
        return {
            "error": "LLM request failed",
            "details": str(e)
        }