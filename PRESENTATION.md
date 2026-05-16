# 🔥 Roast My Code — Hackathon Presentation

## 🎪 Slide 1: Title

```
╔══════════════════════════════════════════════╗
║  🔥 ROAST MY CODE — Thánh Chửi Code       ║
║  "Paste code in, get roasted out!"         ║
║  Mini Hackathon: AI Coding × Funny Stuff  ║
╚══════════════════════════════════════════════╝
```

---

## 🎯 Slide 2: Problem

**Developer pain points:**
- Code reviews are boring 😴
- Linting output is dry and technical 📏
- Nobody actually reads your code... until it breaks 💥

**Our insight:** Developers LOVE memes, roasts, and Vietnamese humor. 
What if code review was *actually fun*?

---

## 💡 Slide 3: Solution

**Roast My Code** — An AI-powered code roasting engine with:

| Feature | Description |
|---------|-------------|
| 📋 **Paste Code** | Dán code trực tiếp vào web UI |
| 🔗 **GitHub URL** | Fetch code từ GitHub public repo |
| 🤖 **AI Roasting** | AI phân tích code và "chửi" hài hước |
| 🔥 **Intensity Slider** | Chọn độ cay: Mild → Nuclear |
| 📊 **Code Stats** | Hiển thị "tội danh" của code |
| 🎨 **Fire UI** | Giao diện animation lửa bắt mắt |

---

## 🏗️ Slide 4: Architecture

```
┌──────────────┐     ┌──────────────┐     ┌──────────────┐
│   Frontend   │────▶│   Backend    │────▶│   AI Engine  │
│  Vite+React  │     │ Flask (5050) │     │  Template +  │
│  Port 3000   │     │              │     │  OpenCode AI │
└──────────────┘     └──────────────┘     └──────────────┘
       │                    │                     │
       ▼                    ▼                     ▼
  ┌─────────┐        ┌──────────┐          ┌──────────┐
  │ Fire BG │        │ Code     │          │ Roast    │
  │ Anim    │        │ Analyzer │          │ Engine   │
  │ Typewrit│        │ (patterns│          │ (template│
  │ Effect  │        │  finder) │          │  library)│
  └─────────┘        └──────────┘          └──────────┘
```

---

## 📁 Slide 5: Project Structure — AGENT.md•SKILL.md•RULE.md

### AGENT.md — AI Persona
> Định nghĩa "Roast Master 3000": 
> Gordon Ramsay × Vietnamese street vendor × Stand-up comedian
> Tone: 70% savage, 20% insight, 10% existential dread

### SKILL.md — Roast Pipeline  
> Workflow 5 bước: Receive → Analyze → Select Templates → Compose → Output
> 12+ pattern detectors: `var`, console.log, TODO, empty catch, magic numbers...

### RULE.md — Code of Conduct
> 10 luật chơi: Roast code không roast người, luôn kèm constructive tip,
> tôn trọng privacy, giới hạn độ cay theo yêu cầu

---

## 🔬 Slide 6: How It Works

### Code Analysis Engine (`code_analyzer.py`)
Phát hiện 12+ "tội danh" trong code:

| Pattern | Trigger |
|---------|---------|
| 🦖 `var` usage | `var ` in JS/TS |
| 📔 console.log abuse | 5+ `console.log()` |
| 📋 TODO graveyard | `// TODO: fix later` |
| 🧟 Zombie code | Commented-out code blocks |
| 🙈 Empty catch | `catch(e) {}` |
| 📖 Function novel | 100+ line functions |
| 🕳️ Callback hell | 5+ nested braces |
| 🔮 Magic numbers | `42`, `1337`, `9000` |
| 🦥 `any` type | `: any` in TypeScript |

### Roast Engine (`roast_engine.py`)
- 50+ Vietnamese-English roast templates
- Pattern → Template mapping
- Dynamic intensity scoring
- Contextual tips

---

## 🎨 Slide 7: UI/UX

- **Dark theme** với fire particles background
- **Tab switcher**: Paste Code ↔ GitHub URL
- **Intensity slider**: 🌶️ → ☠️ Nuclear
- **Typewriter effect**: Roast hiện ra từng chữ
- **Copy & Share buttons**
- **Stats badges**: hiển thị "tội trạng"
- **Responsive**: mobile-friendly

---

## 🧠 Slide 8: AI Integration

### Dual Engine Architecture

| Engine | Pros | Cons |
|--------|------|------|
| **Template** | Luôn chạy, nhanh, miễn phí | Ít sáng tạo |
| **OpenCode AI** | Cực sáng tạo, độc đáo | Cần API key |

**Flow:**
1. Template engine chạy trước → phân tích code + generate roast cơ bản
2. Nếu AI mode bật → gọi OpenCode API (deepseek-v4-flash) để enhance
3. Fallback: Template luôn hoạt động kể cả khi không có API

---

## 📊 Slide 9: Demo Flow

1. **Paste code mẫu** (hoặc dùng code mẫu có sẵn)
2. **Chọn intensity** → Nhấn "ROAST MY CODE!"
3. **Xem typewriter effect** roast hiện ra từng chữ 🔥
4. **Copy roast**, share lên group chat
5. **Thử GitHub mode**: dán link file GitHub public
6. **Khoe với bạn bè**: "Code tao bị AI chửi nè!"

---

## 🚀 Slide 10: Tech Stack

| Layer | Tech |
|-------|------|
| Frontend | Vite + React 18 |
| Styling | CSS3 + Animations |
| Backend | Python Flask |
| AI | Template Engine + OpenCode API |
| Markdown | AGENT.md, SKILL.md, RULE.md |
| Dev tools | npm, pip, git |

---

## 🏆 Slide 11: Why This Wins

1. ✅ **Vui nhộn** — Đúng tinh thần hackathon "làm gì đó vui"
2. ✅ **Đầy đủ** — AGENT.md + SKILL.md + RULE.md
3. ✅ **Thực tế** — Chạy được ngay trên localhost:3000
4. ✅ **Sáng tạo** — Kết hợp AI + Vietnamese humor
5. ✅ **Có ích** — Vừa vui vừa học được best practices
6. ✅ **Demo-ready** — Flow mượt, UI đẹp, không phụ thuộc API
7. ✅ **Cộng đồng** — Dễ share, lan tỏa

---

## 🔮 Slide 12: Future Ideas

- [ ] **VS Code Extension**: Roast ngay trong IDE
- [ ] **GitHub Action**: Auto-roast mỗi PR
- [ ] **Leaderboard**: Ai bị roast cay nhất tuần
- [ ] **Roast Battle**: 2 code đấu roast với nhau
- [ ] **Multi-language support**: Roast bằng tiếng Nhật, Hàn, Pháp...
- [ ] **Voice roast**: Text-to-speech đọc roast bằng giọng hài

---

## 🙏 Slide 13: Thank You!

```
╔══════════════════════════════════════════════╗
║  🔥 Cảm ơn đã xem! Questions?             ║
║                                              ║
║  Try it: http://localhost:3000              ║
║  Repo: ~/project/roast-my-code              ║
║                                              ║
║  "Roast early, roast often!" 🎤             ║
╚══════════════════════════════════════════════╝
```
