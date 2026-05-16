export default function Header() {
  return (
    <header className="header">
      <div>
        <span className="header-emoji">🔥</span>
        <span className="header-emoji" style={{ animationDelay: '0.15s' }}>💀</span>
        <span className="header-emoji" style={{ animationDelay: '0.3s' }}>🤡</span>
      </div>
      <h1 className="header-title">
        Roast My Code
      </h1>
      <p className="header-subtitle">
        Thánh Chửi Code — Paste code vào, nhận roast ra! 🔥
      </p>
    </header>
  )
}
