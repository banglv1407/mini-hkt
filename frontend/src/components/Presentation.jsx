import { useState } from 'react'

const SLIDES = [
  {
    title: "🔥 Roast My Code",
    subtitle: "Thánh Chửi Code",
    content: `"Paste code in, get roasted out!"

Mini Hackathon: AI Coding × Something Funny`,
    emoji: "🎪"
  },
  {
    title: "🎯 Vấn Đề",
    content: `**Developer pain points:**
• Code reviews nhàm chán 😴
• Linting khô khan, kỹ thuật 📏
• Không ai đọc code của bạn... đến khi nó vỡ 💥

**Insight:** Devs MÊ memes, roasts, và hài hước Việt Nam.
Sao không làm code review vui lên?`,
  },
  {
    title: "💡 Giải Pháp",
    content: `**Roast My Code** — AI-powered code roasting engine:

| 📋 | **Paste Code** — Dán code trực tiếp |
| 🔗 | **GitHub URL** — Fetch code từ GitHub |
| 🤖 | **AI Roasting** — Template + OpenCode AI |
| 🔥 | **Intensity Slider** — Mild → Nuclear |
| 📊 | **Code Stats** — Hiển thị "tội danh" |
| 🎨 | **Fire UI** — Animation lửa + typewriter |`,
  },
  {
    title: "🏗️ Kiến Trúc",
    content: `┌──────────┐     ┌──────────┐     ┌──────────┐
│ Frontend │────▶│ Backend  │────▶│   AI     │
│ Vite+React│    │ Flask    │     │ Engine   │
│ Port 3000│     │ Port 5050│     │ Template │
└──────────┘     └──────────┘     │ + OpenC  │
                                  └──────────┘

**Dual Engine:**
• **Template** — Luôn chạy, nhanh, miễn phí
• **AI Mode** — OpenCode API, siêu sáng tạo
• **Fallback** — Template luôn hoạt động`,
  },
  {
    title: "📁 Ba File Linh Hồn",
    content: `**AGENT.md** — AI Persona
> "Roast Master 3000": Gordon Ramsay × 
> Vietnamese street vendor × Stand-up comedian

**SKILL.md** — Roast Pipeline
> 5 bước: Receive → Analyze → Templates → Compose → Output
> 12+ pattern detectors

**RULE.md** — Code of Conduct
> 10 luật: Roast code không roast người,
> luôn kèm tip, tôn trọng privacy`,
  },
  {
    title: "🔬 Phân Tích Code",
    content: `**12+ "Tội Danh" Được Phát Hiện:**

| 🦖 | \`var\` usage — "code từ thời IE6" |
| 📔 | console.log abuse — "debug hay blog?" |
| 📋 | TODO graveyard — "lời hứa không làm" |
| 🧟 | Zombie code — "code chết trong tủ lạnh" |
| 🙈 | Empty catch — "thấy bug nhắm mắt bỏ qua" |
| 📖 | Function novel — "100+ dòng, tiểu thuyết" |
| 🕳️ | Callback hell — "Inception không Leo" |
| 🔮 | Magic numbers — "số từ trên trời rơi" |
| 🦥 | \`any\` type — "AnyScript instead of TS" |`,
  },
  {
    title: "🎨 Giao Diện",
    content: `**Dark theme với animation lửa:**

• ✨ **Fire particles** background
• 📋 **Tab switcher**: Paste Code ↔ GitHub URL
• 🌶️ **Intensity slider**: Mild → ☠️ Nuclear
• ⌨️ **Typewriter effect**: roast hiện từng chữ
• 📤 **Copy & Share** buttons
• 📊 **Stats badges**: hiển thị "tội trạng"
• 📱 **Responsive**: mobile-friendly`,
  },
  {
    title: "🤖 AI Integration",
    content: `**Dual Engine Architecture:**

**Template Engine:**
• 50+ roast templates Việt-Anh
• Pattern → Template mapping
• Dynamic intensity scoring
• Contextual tips

**AI Mode (OpenCode):**
• Model: deepseek-v4-flash
• Temperature: 0.9 (sáng tạo max)
• Max 200 words response
• Fallback to template if API fails`,
  },
  {
    title: "🚀 Tech Stack",
    content: `| Layer | Technology |
|-------|-----------|
| Frontend | React 18 · Vite 6 |
| Styling | CSS3 · Custom Animations |
| Backend | Python Flask 3.1 |
| Analysis | Custom Pattern Detector |
| Roast | Template Library (50+) |
| AI | OpenCode API (deepseek) |
| Docs | AGENT.md · SKILL.md · RULE.md |`,
  },
  {
    title: "🏆 Tại Sao Dự Án Này Thắng?",
    content: `1. ✅ **Vui nhộn** — Đúng tinh thần hackathon
2. ✅ **Đầy đủ** — AGENT + SKILL + RULE
3. ✅ **Thực tế** — Chạy ngay localhost:3000
4. ✅ **Sáng tạo** — AI + Vietnamese humor
5. ✅ **Có ích** — Vừa vui vừa học best practices
6. ✅ **Demo-ready** — Flow mượt, UI đẹp
7. ✅ **Cộng đồng** — Dễ share, lan tỏa`,
  },
  {
    title: "🔮 Tương Lai",
    content: `• [ ] **VS Code Extension** — Roast trong IDE
• [ ] **GitHub Action** — Auto-roast mỗi PR
• [ ] **Leaderboard** — Ai bị roast cay nhất tuần
• [ ] **Roast Battle** — 2 code đấu với nhau
• [ ] **Multi-language** — Tiếng Nhật, Hàn, Pháp...
• [ ] **Voice roast** — TTS đọc roast giọng hài`,
  },
  {
    title: "🙏 Cảm Ơn!",
    content: `**Roast My Code — Thánh Chửi Code**

🔥 Try it: http://localhost:3000
📂 Repo: ~/project/roast-my-code

"Roast early, roast often!" 🎤

---
Made with ❤️‍🔥 for Mini Hackathon
*"Code không sợ bug, chỉ sợ bị roast!"*`,
    emoji: "🎤"
  },
]

export default function Presentation() {
  const [currentSlide, setCurrentSlide] = useState(0)

  const goNext = () => {
    if (currentSlide < SLIDES.length - 1) setCurrentSlide(currentSlide + 1)
  }
  const goPrev = () => {
    if (currentSlide > 0) setCurrentSlide(currentSlide - 1)
  }

  const slide = SLIDES[currentSlide]

  return (
    <div style={{ maxWidth: 800, margin: '0 auto' }}>
      {/* Slide counter */}
      <div style={{
        textAlign: 'center',
        marginBottom: '1rem',
        fontSize: '0.85rem',
        color: 'var(--text-muted)',
      }}>
        Slide {currentSlide + 1} / {SLIDES.length}
      </div>

      {/* Progress bar */}
      <div style={{
        height: 4,
        background: 'var(--border)',
        borderRadius: 2,
        marginBottom: '1.5rem',
        overflow: 'hidden',
      }}>
        <div style={{
          height: '100%',
          width: `${((currentSlide + 1) / SLIDES.length) * 100}%`,
          background: 'linear-gradient(90deg, #ffd700, #ff6b35, #ff4500)',
          borderRadius: 2,
          transition: 'width 0.4s ease',
        }} />
      </div>

      {/* Slide card */}
      <div className="input-card" style={{
        minHeight: 400,
        animation: 'fadeInUp 0.4s ease',
      }}>
        {/* Emoji */}
        {slide.emoji && (
          <div style={{ fontSize: '3rem', textAlign: 'center', marginBottom: '0.5rem' }}>
            {slide.emoji}
          </div>
        )}

        {/* Title */}
        <h2 style={{
          fontSize: '1.8rem',
          fontWeight: 800,
          textAlign: 'center',
          marginBottom: slide.subtitle ? '0.25rem' : '1.5rem',
          background: 'linear-gradient(180deg, #ffd700, #ff6b35, #ff4500)',
          WebkitBackgroundClip: 'text',
          WebkitTextFillColor: 'transparent',
        }}>
          {slide.title}
        </h2>

        {/* Subtitle */}
        {slide.subtitle && (
          <p style={{
            textAlign: 'center',
            color: 'var(--text-muted)',
            marginBottom: '1.5rem',
            fontSize: '1.1rem',
          }}>
            {slide.subtitle}
          </p>
        )}

        {/* Content */}
        <div style={{
          fontSize: '0.95rem',
          lineHeight: 2,
          color: '#d0d0e0',
          whiteSpace: 'pre-wrap',
        }}>
          {slide.content}
        </div>
      </div>

      {/* Navigation */}
      <div style={{
        display: 'flex',
        justifyContent: 'center',
        gap: '1rem',
        marginTop: '1rem',
      }}>
        <button
          className="action-btn"
          onClick={goPrev}
          disabled={currentSlide === 0}
          style={{ opacity: currentSlide === 0 ? 0.4 : 1 }}
        >
          ◀ Trước
        </button>
        <button
          className="action-btn"
          onClick={goNext}
          disabled={currentSlide === SLIDES.length - 1}
          style={{ opacity: currentSlide === SLIDES.length - 1 ? 0.4 : 1 }}
        >
          Sau ▶
        </button>
      </div>

      {/* Dot indicators */}
      <div style={{
        display: 'flex',
        justifyContent: 'center',
        gap: '0.4rem',
        marginTop: '0.75rem',
        flexWrap: 'wrap',
      }}>
        {SLIDES.map((_, i) => (
          <button
            key={i}
            onClick={() => setCurrentSlide(i)}
            style={{
              width: 10,
              height: 10,
              borderRadius: '50%',
              border: 'none',
              background: i === currentSlide
                ? 'var(--primary)'
                : 'var(--border)',
              cursor: 'pointer',
              transition: 'all 0.3s ease',
              boxShadow: i === currentSlide
                ? '0 0 8px var(--primary-glow)'
                : 'none',
            }}
          />
        ))}
      </div>
    </div>
  )
}
