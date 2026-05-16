"""
main.py — Roast Master Backend API
Flask server xử lý roast request từ frontend
"""
import re
import httpx
from flask import Flask, request, jsonify
from flask_cors import CORS
from code_analyzer import analyze_code
from roast_engine import generate_template_roast
from ai_client import generate_ai_roast, AI_ENABLED

app = Flask(__name__)
CORS(app)

MAX_CODE_LENGTH = 50000  # 50KB
MAX_GITHUB_FETCH_SIZE = 100000  # 100KB


def github_to_raw(url: str) -> str:
    """Convert GitHub URL to raw URL"""
    # https://github.com/user/repo/blob/branch/path
    match = re.match(r'https?://github\.com/([^/]+)/([^/]+)/blob/([^/]+)/(.+)', url)
    if match:
        user, repo, branch, path = match.groups()
        return f"https://raw.githubusercontent.com/{user}/{repo}/{branch}/{path}"
    return None


@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({
        "status": "ok",
        "ai_enabled": AI_ENABLED,
        "service": "Roast Master 3000 🔥"
    })


@app.route('/api/roast', methods=['POST'])
def roast_code():
    """Roast code from direct paste"""
    data = request.get_json()
    if not data:
        return jsonify({"error": "No data provided"}), 400
    
    code = data.get('code', '')
    
    if not code or not code.strip():
        profile = analyze_code("")
        result = generate_template_roast(profile)
        result['code_length'] = 0
        return jsonify(result)
    
    if len(code) > MAX_CODE_LENGTH:
        code = code[:MAX_CODE_LENGTH] + "\n// ... (truncated — cháu sợ đọc hết quá! 😱)"
    
    # Analyze code
    profile = analyze_code(code)
    
    # Generate template roast
    result = generate_template_roast(profile, code[:200])
    result['code_length'] = len(code)
    result['ai_generated'] = False
    
    # AI enhancement (if enabled)
    if AI_ENABLED:
        ai_roast = generate_ai_roast(code[:3000], profile.patterns, profile.language)
        if ai_roast:
            result['roast'] = ai_roast
            result['ai_generated'] = True
    
    return jsonify(result)


@app.route('/api/roast-github', methods=['POST'])
def roast_github():
    """Fetch code from GitHub URL and roast it"""
    data = request.get_json()
    if not data:
        return jsonify({"error": "No data provided"}), 400
    
    url = data.get('url', '').strip()
    
    if not url:
        return jsonify({"error": "No URL provided"}), 400
    
    # Convert to raw URL
    raw_url = github_to_raw(url)
    
    if not raw_url:
        # Try direct raw URL
        if 'raw.githubusercontent.com' in url:
            raw_url = url
        else:
            return jsonify({
                "roast": "🚫 Link GitHub không hợp lệ chú ơi! Cháu cần link file cụ thể, ví dụ:\n`https://github.com/user/repo/blob/main/file.js`",
                "intensity": "❌",
                "patterns_found": ["invalid_url"],
                "score": 0,
                "code_length": 0,
                "ai_generated": False
            })
    
    # Fetch from GitHub
    try:
        with httpx.Client(timeout=10.0, follow_redirects=True) as client:
            response = client.get(raw_url)
            response.raise_for_status()
            code = response.text
    except Exception as e:
        return jsonify({
            "roast": f"🚫 Không fetch được code từ GitHub: {str(e)}\nLink có public không chú? Cháu không hack được private repo đâu! 😅",
            "intensity": "❌",
            "patterns_found": ["fetch_failed"],
            "score": 0,
            "code_length": 0,
            "ai_generated": False
        })
    
    if len(code) > MAX_GITHUB_FETCH_SIZE:
        code = code[:MAX_GITHUB_FETCH_SIZE] + "\n// ... (file to quá cháu chỉ đọc {0} dòng đầu thôi — sợ quá! 😱)".format(MAX_GITHUB_FETCH_SIZE // 50)
    
    # Analyze and roast
    profile = analyze_code(code)
    result = generate_template_roast(profile, code[:200])
    result['code_length'] = len(code)
    result['source_url'] = url
    result['ai_generated'] = False
    
    # AI enhancement (if enabled)
    if AI_ENABLED:
        ai_roast = generate_ai_roast(code[:3000], profile.patterns, profile.language)
        if ai_roast:
            result['roast'] = ai_roast
            result['ai_generated'] = True
    
    return jsonify(result)


@app.route('/api/roast-ai', methods=['POST'])
def roast_with_ai():
    """Roast with AI enhancement (requires API key)"""
    if not AI_ENABLED:
        return jsonify({
            "roast": "🚫 AI mode chưa được setup chú ơi! Chạy `export OPENCODE_API_KEY=...` trước khi start backend nha!\nNhưng template roast vẫn xịn sò mà, thử đi! 🔥",
            "intensity": "❌",
            "patterns_found": ["ai_not_configured"],
            "score": 0,
            "code_length": 0,
            "ai_generated": False
        })
    
    data = request.get_json()
    if not data:
        return jsonify({"error": "No data provided"}), 400
    
    code = data.get('code', '')
    if not code or not code.strip():
        return jsonify({"error": "No code provided"}), 400
    
    profile = analyze_code(code[:MAX_CODE_LENGTH])
    base_result = generate_template_roast(profile)
    
    # Try AI enhancement
    ai_roast = generate_ai_roast(code[:3000], profile.patterns, profile.language)
    
    if ai_roast:
        base_result['roast'] = ai_roast
        base_result['ai_generated'] = True
    
    return jsonify(base_result)


if __name__ == '__main__':
    print("=" * 50)
    print("🔥 Roast Master 3000 Backend")
    print(f"🤖 AI Mode: {'ENABLED 🤖' if AI_ENABLED else 'DISABLED (using templates)'}")
    print("=" * 50)
    app.run(host='0.0.0.0', port=5050, debug=True)
