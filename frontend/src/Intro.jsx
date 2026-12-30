import { useLayoutEffect, useRef, useState } from 'react'
import './intro.css'

const name = 'Artificial Reasoning and Information Engine for Support'

export default function Intro() {
  const [open, setOpen] = useState(true)
  const ref = useRef(null)

  useLayoutEffect(() => {
    if (!open) return
    const dialog = ref.current
    dialog.showModal()
    const timer = window.setTimeout(() => setOpen(false), 2800)
    return () => {
      window.clearTimeout(timer)
      dialog.close()
    }
  }, [open])

  if (!open) return null
  return (
    <dialog className="intro" ref={ref} aria-label={name}
      onCancel={() => setOpen(false)} onClick={() => setOpen(false)}>
      <div className="intro-lockup" aria-hidden="true">
        <div className="intro-sky">
          <svg viewBox="0 0 360 150" fill="none">
            {[-15, 15].map(angle => (
              <g key={angle} transform={`rotate(${angle} 180 75)`}>
                <ellipse cx="180" cy="75" rx="162" ry="39" pathLength="1"/>
                <circle cx="18" cy="75" r="2.5"/>
                <circle cx="342" cy="75" r="2.5"/>
              </g>
            ))}
            <path d="M180 0 Q181 10 190 11 Q181 12 180 22 Q179 12 170 11 Q179 10 180 0"/>
          </svg>
          <img className="intro-mark" src="/aries-ribbon.png" alt="" />
        </div>
        <div className="intro-title">
          {Array.from('ARIES', (letter, i) => (
            <span key={letter} style={{ animationDelay: 180 + i * 65 + 'ms' }}>{letter}</span>
          ))}
        </div>
        <div className="intro-name">
          <b>A</b>rtificial <b>R</b>easoning and <b>I</b>nformation{' '}
          <b>E</b>ngine for <b>S</b>upport
        </div>
      </div>
      <button className="intro-skip" autoFocus>Skip <span aria-hidden="true">→</span></button>
    </dialog>
  )
}

