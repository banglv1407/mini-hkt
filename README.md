# 🔥 Roast My Code — Thánh Chửi Code

> *"Paste code in, get roasted out!"*

Một web app vui nhộn dùng AI để "roast" (chửi yêu) code của bạn — 
vừa hài hước vừa giúp phát hiện bad practices trong code.

Built for **Mini Hackathon: AI Coding × Something Funny**.

---

## 🎯 Features

- 📋 **Paste Code** — Dán code trực tiếp vào textarea
- 🔗 **GitHub URL** — Dán link file GitHub, tự fetch code về roast
- 🔥 **Intensity Slider** — Chọn độ cay: 🌶️ Mild → ☠️ Nuclear
- 🤖 **AI-Powered** — Template engine + OpenCode AI (optional)
- 📊 **Code Analysis** — Phân tích 12+ "tội danh" (var, console.log, TODO, empty catch...)
- ✨ **Typewriter Effect** — Roast hiện ra từng chữ kịch tính
- 🎨 **Fire UI** — Animation lửa nền, dark theme
- 📤 **Copy & Share** — Copy roast hoặc share lên mạng xã hội

---

## 🏗️ Project Structure

```
roast-my-code/
├── AGENT.md              # AI Persona: "Roast Master 3000"
├── SKILL.md              # Roast pipeline workflow
├── RULE.md               # Code of conduct & ethics
├── PRESENTATION.md       # Hackathon presentation
├── README.md             # This file
├── backend/
│   ├── main.py           # Flask API server (port 5050)
│   ├── code_analyzer.py  # Code pattern detection
│   ├── roast_engine.py   # Template-based roast generator
│   ├── ai_client.py      # OpenCode AI integration
│   ├── .env              # API key config
│   └── requirements.txt
└── frontend/
    ├── src/
    │   ├── App.jsx
    │   ├── index.css
    │   └── components/
    │       ├── Header.jsx
    │       ├── CodeInput.jsx
    │       ├── RoastOutput.jsx
    │       └── FireBackground.jsx
    ├── index.html
    ├── vite.config.js
    └── package.json
```

---

## 🚀 Quick Start

### Prerequisites
- Node.js ≥ 18
- Python ≥ 3.10
- npm

### 1. Start Backend

```bash
cd backend
pip install -r requirements.txt
python3 main.py
# → Backend running on http://localhost:5050
```

### 2. Start Frontend

```bash
cd frontend
npm install
npm run dev
# → Frontend running on http://localhost:3000
```

### 3. Open Browser

Navigate to **http://localhost:3000** and start roasting! 🔥

---

## 🤖 Enable AI Mode (Optional)

Roast Master works perfectly with its built-in template engine. 
But if you want **AI-enhanced creative roasts**:

1. Get an API key from [OpenCode](https://opencode.ai)
2. Set environment variable:
   ```bash
   export OPENCODE_API_KEY="your-key-here"
   ```
3. Restart backend — AI mode auto-activates!

---

## 📖 The Three Sacred Files

### `AGENT.md` — Who roasts?

Defines the **Roast Master 3000 persona**:
- Tone: Gordon Ramsay × Vietnamese street vendor
- Voice: Savage but constructive
- Special moves: Specific code references, Vietnamese-English mix

### `SKILL.md` — How to roast?

The **5-step roast pipeline**:
1. Receive input (paste / GitHub URL)
2. Analyze code (12+ pattern detectors)
3. Select roast templates (50+ in library)
4. Compose roast (opening → body → tip → verdict)
5. Output structured result

### `RULE.md` — Roasting ethics

10 golden rules:
- Roast CODE, never the coder
- Always include a constructive tip
- Respect privacy & copyright
- Nuclear mode only on request
- No discrimination

---

## 🎨 Screenshots

```
╔══════════════════════════════════════════╗
║  🔥💀🤡  ROAST MY CODE                 ║
║  Thánh Chửi Code                        ║
║                                          ║
║  ┌─ Tab: [📋 Paste Code] [🔗 GitHub] ─┐║
║  │                                      │║
║  │  ┌──────────────────────────────┐   │║
║  │  │ var x = 10;                  │   │║
║  │  │ console.log("here");         │   │║
║  │  │ // TODO: fix later           │   │║
║  │  └──────────────────────────────┘   │║
║  │                                      │║
║  │  Độ cay: [🌶️──●──🔥🔥──☠️]       │║
║  │                                      │║
║  │  [ 🔥 ROAST MY CODE! 🔥 ]           │║
║  └──────────────────────────────────────┘║
║                                          ║
║  ┌─ Output ──────────────────────────┐  ║
║  │ 🔥🔥 SPICY          Score: 7.5/10 │  ║
║  │                                    │  ║
║  │ Úi dời ơi! Code gì đây...        │  ║
║  │ `x` — đặt tên biến kiểu này...   │  ║
║  │ console.log khắp nơi...           │  ║
║  │ TODO = Tối Ơi Đừng...            │  ║
║  │                                    │  ║
║  │ 💡 Mẹo: Đặt tên biến mô tả...    │  ║
║  │                                    │  ║
║  │ [📋 Copy] [📤 Share] [🔄 New]     │  ║
║  └────────────────────────────────────┘  ║
╚══════════════════════════════════════════╝
```

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|------------|
| Frontend | React 18, Vite 6 |
| Backend | Python Flask 3.1 |
| Code Analysis | Custom pattern detector (pure Python) |
| Roast Engine | Template library (50+ roasts) |
| AI (optional) | OpenCode API (deepseek-v4-flash) |
| Styling | CSS3, custom animations |

---

## 📝 License

MIT — roast freely! 🔥

---

**Made with ❤️‍🔥 for Hackathon**

*"Code không sợ bug, chỉ sợ bị roast!"*
