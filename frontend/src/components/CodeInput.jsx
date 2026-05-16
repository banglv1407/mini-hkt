import { useState } from 'react'

const PLACEHOLDER_CODE = `// Dán code của chú vào đây nè~
var x = 10;
var y = 20;

function doMagic(d, e) {
  console.log("here");
  console.log("there");
  // TODO: fix this mess later
  console.log("everywhere");
  for(var i = 0; i < 100; i++) {
    x = x + i;
    // Old code below, just in case
    // var temp = calcSomething(x, y, 42);
    // return temp * 999;
  }
  try {
    fetch("https://api.example.com/data")
  } catch(e) {}
  return x + y;
}`

export default function CodeInput({ mode, onSubmit, isLoading }) {
  const [code, setCode] = useState('')
  const [url, setUrl] = useState('')
  const [intensity, setIntensity] = useState(2)

  const intensityEmojis = ['🌶️', '🌶️🌶️', '🔥🔥', '☠️']

  const handleSubmit = (e) => {
    e.preventDefault()
    if (mode === 'paste') {
      const text = code.trim() || PLACEHOLDER_CODE
      onSubmit(text)
    } else {
      if (!url.trim()) return
      onSubmit(url.trim())
    }
  }

  const handlePasteExample = () => {
    setCode(PLACEHOLDER_CODE)
  }

  if (mode === 'paste') {
    return (
      <form onSubmit={handleSubmit}>
        <div className="input-card">
          <div className="code-textarea-wrapper">
            <textarea
              className="code-textarea"
              value={code}
              onChange={(e) => setCode(e.target.value)}
              placeholder={PLACEHOLDER_CODE}
              spellCheck={false}
            />
            <span className="char-count">
              {code.length.toLocaleString()} chars
            </span>
          </div>

          <div style={{ display: 'flex', gap: '0.5rem', marginTop: '0.75rem' }}>
            <button
              type="button"
              className="action-btn"
              onClick={handlePasteExample}
              style={{ fontSize: '0.8rem' }}
            >
              📋 Dán code mẫu
            </button>
            <button
              type="button"
              className="action-btn"
              onClick={() => setCode('')}
              style={{ fontSize: '0.8rem' }}
            >
              🗑️ Xóa
            </button>
          </div>

          {/* Intensity Slider */}
          <div className="intensity-group">
            <span className="intensity-label">Độ cay:</span>
            <input
              type="range"
              className="intensity-slider"
              min="0"
              max="3"
              value={intensity}
              onChange={(e) => setIntensity(Number(e.target.value))}
            />
            <span className="intensity-value">{intensityEmojis[intensity]}</span>
          </div>

          <button
            type="submit"
            className="roast-btn"
            disabled={isLoading}
          >
            {isLoading ? (
              <span className="roasting-text">
                <span className="spinner" />
                Đang roast...
              </span>
            ) : (
              <span className="roasting-text">
                🔥 ROAST MY CODE! 🔥
              </span>
            )}
            <span className="btn-shine" />
          </button>
        </div>
      </form>
    )
  }

  // GitHub URL mode
  return (
    <form onSubmit={handleSubmit}>
      <div className="input-card">
        <div className="url-input-group">
          <input
            type="url"
            className="url-input"
            value={url}
            onChange={(e) => setUrl(e.target.value)}
            placeholder="https://github.com/user/repo/blob/main/file.js"
            disabled={isLoading}
          />
        </div>
        
        <p style={{ fontSize: '0.8rem', color: 'var(--text-muted)', marginTop: '0.75rem' }}>
          🔗 Dán link file GitHub công khai — cháu sẽ fetch code về và roast cho chú!
        </p>

        <button
          type="submit"
          className="roast-btn"
          disabled={isLoading || !url.trim()}
        >
          {isLoading ? (
            <span className="roasting-text">
              <span className="spinner" />
              Đang fetch & roast...
            </span>
          ) : (
            <span className="roasting-text">
              🔥 ROAST THIS GITHUB! 🔥
            </span>
          )}
          <span className="btn-shine" />
        </button>
      </div>
    </form>
  )
}
