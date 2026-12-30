import {memo} from 'react'

export function Mark(){
  return <img className="aries-mark" src="/aries-ribbon.png" alt="" width="42" height="42" />
}

export default memo(function Landscape(){
  return <svg className="landscape" viewBox="0 0 800 164" aria-hidden="true">
    <defs>
      <radialGradient id="halo"><stop stopColor="#FF5F40" stopOpacity=".27"/><stop offset="1" stopColor="#FF5F40" stopOpacity="0"/></radialGradient>
      <linearGradient id="sun" x2="0" y2="1"><stop stopColor="#FFB5A6"/><stop offset=".5" stopColor="#FF5F40"/><stop offset="1" stopColor="#B93422"/></linearGradient>
      <linearGradient id="edge"><stop/><stop offset=".23" stopColor="white"/><stop offset=".77" stopColor="white"/><stop offset="1"/></linearGradient>
      <mask id="fade"><rect width="800" height="164" fill="url(#edge)"/></mask>
      <clipPath id="disk"><circle cx="400" cy="94" r="52"/></clipPath>
    </defs>
    <ellipse cx="400" cy="100" rx="218" ry="103" fill="url(#halo)"/>
    <g mask="url(#fade)">
      {Array.from({length:84},(_,i)=><circle key={i} cx={(i*137.6)%800} cy={10+(i*i*3.43)%108} r={i%7===0?1.1:.55} fill="#FFB5A6" opacity=".6"/>)}
      <circle cx="400" cy="94" r="52" fill="url(#sun)"/>
      <g clipPath="url(#disk)">{Array.from({length:16},(_,i)=><rect key={i} x="340" y={74+4.7*i} width="120" height={.25+i*.17} fill="#101310"/>)}</g>
      {[0,1,2].map((j)=><g key={j}>
        {Array.from({length:26},(_,i)=>{
          const t=i/25
          const d=[
            `M0 76 Q128 ${36+t*118} 240 ${84+t*61} T430 ${105+t*45} T638 ${70+t*78} T800 90`,
            `M0 95 C185 ${142-t*54} 214 ${46+t*104} 355 ${105+t*45} S580 ${48+t*133} 800 74`,
            `M0 84 C133 ${55+t*124} 200 ${116+t*30} 354 ${128+t*30} S615 ${39+t*123} 800 109`
          ][j]
          return <path key={i} d={i?d:d+' V170 H0 Z'} fill={i?'none':'#080B09'} stroke={['#8C3529','#CC4C33','#FF5F40'][j]} strokeWidth=".85" strokeOpacity={(1-t)**1.5*.88}/>
        })}
      </g>)}
    </g>
  </svg>
})

