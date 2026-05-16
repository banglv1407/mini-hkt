import { useState, useCallback } from 'react'
import Header from './components/Header.jsx'
import CodeInput from './components/CodeInput.jsx'
import RoastOutput from './components/RoastOutput.jsx'
import FireBackground from './components/FireBackground.jsx'
import Presentation from './components/Presentation.jsx'

const API_BASE = '/api'

export default function App() {
  const [roastResult, setRoastResult] = useState(null)
  const [isLoading, setIsLoading] = useState(false)
  const [activeTab, setActiveTab] = useState('paste')
  const [error, setError] = useState(null)

  const handleRoastCode = useCallback(async (code) => {
    setIsLoading(true)
    setError(null)
    setRoastResult(null)

    try {
      const res = await fetch(`${API_BASE}/roast`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ code }),
      })
      if (!res.ok) throw new Error(`Server lỗi: ${res.status}`)
      const data = await res.json()
      setRoastResult(data)
    } catch (err) {
      setError(err.message)
    } finally {
      setIsLoading(false)
    }
  }, [])

  const handleRoastGithub = useCallback(async (url) => {
    setIsLoading(true)
    setError(null)
    setRoastResult(null)

    try {
      const res = await fetch(`${API_BASE}/roast-github`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ url }),
      })
      const data = await res.json()
      setRoastResult(data)
    } catch (err) {
      setError(err.message)
    } finally {
      setIsLoading(false)
    }
  }, [])

  const handleReset = useCallback(() => {
    setRoastResult(null)
    setError(null)
  }, [])

  return (
    <>
      <FireBackground />
      <Header />
      <main className="main-container">
        {/* Tab Switcher */}
        <div className="tab-switcher">
          <button
            className={`tab-btn ${activeTab === 'paste' ? 'active' : ''}`}
            onClick={() => { setActiveTab('paste'); handleReset() }}
          >
            📋 Paste Code
          </button>
          <button
            className={`tab-btn ${activeTab === 'github' ? 'active' : ''}`}
            onClick={() => { setActiveTab('github'); handleReset() }}
          >
            🔗 GitHub URL
          </button>
          <button
            className={`tab-btn ${activeTab === 'presentation' ? 'active' : ''}`}
            onClick={() => { setActiveTab('presentation'); handleReset() }}
          >
            📽️ Thuyết Trình
          </button>
        </div>

        {/* Presentation Mode */}
        {activeTab === 'presentation' && (
          <Presentation />
        )}

        {/* Input Area (only for paste/github modes) */}
        {activeTab !== 'presentation' && (
          <CodeInput
            mode={activeTab}
            onSubmit={activeTab === 'paste' ? handleRoastCode : handleRoastGithub}
            isLoading={isLoading}
          />
        )}

        {/* Error */}
        {error && (
          <div className="output-card" style={{ borderColor: 'var(--danger)', marginTop: '1rem' }}>
            <div className="roast-content" style={{ color: 'var(--danger)' }}>
              🚫 Lỗi: {error}
            </div>
          </div>
        )}

        {/* Loading State */}
        {isLoading && (
          <div className="output-card" style={{ marginTop: '1rem', textAlign: 'center' }}>
            <div className="spinner" style={{ margin: '0 auto 1rem', width: 40, height: 40 }} />
            <div style={{ color: 'var(--text-muted)' }}>
              🔥 Đang phân tích code... Cháu đang tìm tội danh nè...
            </div>
          </div>
        )}

        {/* Result */}
        {roastResult && !isLoading && (
          <div style={{ marginTop: '1rem' }}>
            <RoastOutput result={roastResult} onReset={handleReset} />
          </div>
        )}
      </main>
      <footer className="footer">
        🔥 Roast Master 3000 — Made with ❤️‍🔥 for Hackathon | 
        <a href="https://github.com" target="_blank" rel="noopener"> AGENT.md</a>
        {' '}·{' '}
        <a href="https://github.com" target="_blank" rel="noopener"> SKILL.md</a>
        {' '}·{' '}
        <a href="https://github.com" target="_blank" rel="noopener"> RULE.md</a>
      </footer>
    </>
  )
}
