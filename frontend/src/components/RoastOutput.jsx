import { useState, useEffect, useRef } from 'react'

function getIntensityClass(intensity) {
  if (!intensity) return 'medium'
  const lower = intensity.toLowerCase()
  if (lower.includes('mild')) return 'mild'
  if (lower.includes('nuclear') || lower.includes('☠️')) return 'nuclear'
  if (lower.includes('spicy') || lower.includes('🔥🔥')) return 'spicy'
  return 'medium'
}

function getIntensityEmoji(intensity) {
  if (!intensity) return '🔥'
  const lower = intensity.toLowerCase()
  if (lower.includes('mild')) return '🌶️'
  if (lower.includes('nuclear') || lower.includes('☠️')) return '💀☠️'
  if (lower.includes('spicy') || lower.includes('🔥🔥')) return '🔥🔥'
  return '🔥'
}

export default function RoastOutput({ result, onReset }) {
  const [displayedRoast, setDisplayedRoast] = useState('')
  const [copied, setCopied] = useState(false)
  const typewriterRef = useRef(null)

  // Typewriter effect
  useEffect(() => {
    if (!result?.roast) return
    
    const fullText = result.roast
    let index = 0
    setDisplayedRoast('')

    const speed = Math.max(15, Math.min(40, fullText.length > 500 ? 15 : 30))
    
    const interval = setInterval(() => {
      if (index < fullText.length) {
        setDisplayedRoast(fullText.slice(0, index + 1))
        index++
      } else {
        clearInterval(interval)
      }
    }, speed)

    return () => clearInterval(interval)
  }, [result?.roast])

  const handleCopy = async () => {
    try {
      await navigator.clipboard.writeText(result.roast)
      setCopied(true)
      setTimeout(() => setCopied(false), 2000)
    } catch {
      // fallback
    }
  }

  const handleShare = () => {
    const text = `🔥 Roast My Code — Verdict: ${result.intensity}\n\n${result.roast}\n\nScore: ${result.score}/10 | #RoastMyCode`
    if (navigator.share) {
      navigator.share({ text })
    } else {
      handleCopy()
    }
  }

  if (!result) return null

  const intensityClass = getIntensityClass(result.intensity)
  const intensityEmoji = getIntensityEmoji(result.intensity)
  const stats = result.stats || {}

  return (
    <div className="output-card">
      {/* Header */}
      <div className="output-header">
        <span className={`intensity-badge ${intensityClass}`}>
          {intensityEmoji} {result.intensity}
        </span>
        <span className="score-display">
          Score: {result.score?.toFixed(1)}/10
        </span>
      </div>

      {/* Roast Content */}
      <div className="roast-content" ref={typewriterRef}>
        {displayedRoast || '🔥'}
      </div>

      {/* Stats */}
      {Object.keys(stats).length > 0 && (
        <div className="stats-row">
          {stats.total_lines > 0 && (
            <span className="stat-chip">
              <span className="stat-emoji">📏</span> {stats.total_lines} dòng
            </span>
          )}
          {stats.total_functions > 0 && (
            <span className="stat-chip">
              <span className="stat-emoji">⚙️</span> {stats.total_functions} functions
            </span>
          )}
          {stats.var_count > 0 && (
            <span className="stat-chip">
              <span className="stat-emoji">🦖</span> {stats.var_count} var
            </span>
          )}
          {stats.console_log_count > 0 && (
            <span className="stat-chip">
              <span className="stat-emoji">📔</span> {stats.console_log_count} console.log
            </span>
          )}
          {stats.todo_count > 0 && (
            <span className="stat-chip">
              <span className="stat-emoji">📋</span> {stats.todo_count} TODO
            </span>
          )}
          {stats.language && stats.language !== 'unknown' && (
            <span className="stat-chip">
              <span className="stat-emoji">💻</span> {stats.language}
            </span>
          )}
          {result.ai_generated && (
            <span className="stat-chip" style={{ borderColor: 'var(--primary)', color: 'var(--primary)' }}>
              <span className="stat-emoji">🤖</span> AI Generated
            </span>
          )}
        </div>
      )}

      {/* Actions */}
      <div className="action-buttons">
        <button className="action-btn copy-btn" onClick={handleCopy}>
          {copied ? '✅ Đã copy!' : '📋 Copy Roast'}
        </button>
        <button className="action-btn" onClick={handleShare}>
          📤 Share
        </button>
        <button className="action-btn new-btn" onClick={onReset}>
          🔄 Roast Code Mới
        </button>
      </div>
    </div>
  )
}
