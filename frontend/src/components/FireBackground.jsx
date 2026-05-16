import { useEffect, useRef } from 'react'

export default function FireBackground() {
  const containerRef = useRef(null)

  useEffect(() => {
    const container = containerRef.current
    if (!container) return

    const createParticle = () => {
      const particle = document.createElement('div')
      particle.className = 'fire-particle'
      
      const size = Math.random() * 5 + 2
      const left = Math.random() * 100
      const drift = (Math.random() - 0.5) * 150
      const duration = Math.random() * 4 + 3
      const delay = Math.random() * 5
      
      particle.style.cssText = `
        left: ${left}%;
        width: ${size}px;
        height: ${size * 2}px;
        animation-duration: ${duration}s;
        animation-delay: ${delay}s;
        --drift: ${drift}px;
        background: hsl(${Math.random() * 30 + 15}, 100%, ${Math.random() * 30 + 50}%);
      `
      
      container.appendChild(particle)
      
      setTimeout(() => {
        particle.remove()
      }, (duration + delay) * 1000 + 500)
    }

    // Create initial particles
    for (let i = 0; i < 30; i++) {
      setTimeout(createParticle, Math.random() * 3000)
    }

    // Keep creating
    const interval = setInterval(() => {
      if (container.children.length < 40) {
        createParticle()
      }
    }, 300)

    return () => clearInterval(interval)
  }, [])

  return <div ref={containerRef} className="fire-bg" />
}
