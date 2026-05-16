"""
ai_client.py — OpenCode AI integration (optional)
Gọi OpenCode API để generate roast chất lượng cao hơn
"""
import os
import httpx
from pathlib import Path
from dotenv import load_dotenv

# Load .env từ thư mục backend
_env_path = Path(__file__).parent / '.env'
load_dotenv(_env_path)

OPENCODE_BASE_URL = "https://opencode.ai/zen/go/v1"
OPENCODE_API_KEY = os.getenv("OPENCODE_API_KEY", "")
AI_ENABLED = bool(OPENCODE_API_KEY and OPENCODE_API_KEY != "your-api-key-1")

SYSTEM_PROMPT = """You are Roast Master 3000, a legendary code reviewer. Your job is to ROAST code savagely but funnily.

RULES:
- Roast the CODE, never the coder personally
- Be specific — reference actual patterns in the code
- Mix Vietnamese and English (chêm tiếng Việt cho mặn)
- Use emojis: 🔥💀🤡🚩☠️👻🎪🦖
- End with ONE genuine tip wrapped in sarcasm
- Keep it under 200 words
- Be creative and hilarious, not generic

TONE: Gordon Ramsay meets Vietnamese street food vendor at 2AM."""


def generate_ai_roast(code: str, patterns: list, language: str) -> str:
    """Gọi OpenCode API để roast code bằng AI (sync version)"""
    if not AI_ENABLED:
        return None
    
    user_prompt = f"""Roast this {language} code! It has these issues: {', '.join(patterns)}.

CODE:
```
{code[:3000]}
```

Give me a savage, funny roast in Vietnamese-English mix. Keep it under 200 words. Be specific!"""
    
    try:
        with httpx.Client(timeout=30.0) as client:
            response = client.post(
                f"{OPENCODE_BASE_URL}/chat/completions",
                headers={
                    "Authorization": f"Bearer {OPENCODE_API_KEY}",
                    "Content-Type": "application/json",
                },
                json={
                    "model": "deepseek-v4-flash",
                    "messages": [
                        {"role": "system", "content": SYSTEM_PROMPT},
                        {"role": "user", "content": user_prompt},
                    ],
                    "max_tokens": 3000,
                    "temperature": 0.9,
                },
            )
            response.raise_for_status()
            data = response.json()
            return data["choices"][0]["message"]["content"]
    except Exception as e:
        print(f"AI roast failed: {e}")
        return None
