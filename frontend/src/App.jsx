import {useEffect,useRef,useState} from 'react'
import {Mark} from './Landscape'
import {stream} from './stream'
import './App.css'

const icons={
  history:'M3 11a9 9 0 1 1 2 7 M3 5v6h6 M12 7v5l3 2',
  arrow:'M6 18 18 6M6 6h12v12',
  send:'M12 20V4M5 11l7-7 7 7',
  work:'M3 7h18v13H3z M8 7V4h8v3 M3 12q9 4 18 0 M12 13v3',
  code:'M7 7l-5 5 5 5M17 7l5 5-5 5M14 4l-4 16',
  folder:'M2 5h8l2 3h10v12H2z',
  user:'M5 21v-2a7 5 0 0 1 14 0v2 M16 7a4 4 0 1 1-8 0 4 4 0 1 1 8 0',
  close:'M5 5l14 14M5 19 19 5',stop:'M6 6H18V18H6Z',
  copy:'M9 9h11v12H9z M15 6V3H4v12h2'
}
function Icon({name}){
  return <svg width="18" height="18" viewBox="0 0 24 24" fill={name==='stop'?'currentColor':'none'} stroke="currentColor" strokeWidth="1.65" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true"><path d={icons[name]}/></svg>
}
const prompts=[['user','About Lekhit','Tell me about Lekhit Zambre.'],['folder','Projects','Show me Lekhit’s best projects.'],['code','Tech stack','What technologies does Lekhit use?']]
function Answer({value}){
  return value.split(/(```[\s\S]*?```|\*\*[^*]+\*\*|`[^`]+`)/g).map((s,i)=>{
    if(s.startsWith('```'))return <pre key={i}>{s.slice(3,-3).replace(/^\w*\n/,'')}</pre>
    if(s.startsWith('**'))return <strong key={i}>{s.slice(2,-2)}</strong>
    if(s.startsWith('`'))return <code key={i}>{s.slice(1,-1)}</code>
    return s
  })
}
function load(){
  try{return JSON.parse(sessionStorage.getItem('aries.turns')||'[]')}catch{return []}
}
export default function App(){
  const [turns,setTurns]=useState(load)
  const [draft,setDraft]=useState('')
  const [job,setJob]=useState(false)
  const [busy,setBusy]=useState(false)
  const [copied,setCopied]=useState('')
  const input=useRef(), request=useRef(), dialog=useRef(), feed=useRef(), follow=useRef(true)
  useEffect(()=>{
    if(!busy){try{sessionStorage.setItem('aries.turns',JSON.stringify(turns))}catch{/* Storage disabled */}}
    if(feed.current&&follow.current)feed.current.scrollTop=feed.current.scrollHeight
  },[turns,busy])
  useEffect(()=>{
    const el=input.current
    el.style.height='auto'
    el.style.height=el.scrollHeight+'px'
  },[draft,job])
  const prefix='Compare Lekhit’s skills with this job description using compare_skills:\n'
  async function ask(text,recruiter=false){
    const question=text.trim()
    if(!question||request.current)return
    const controller=new AbortController()
    request.current=controller
    follow.current=true
    setBusy(true);setDraft('');setJob(false)
    setTurns(prev=>[...prev,{question,recruiter,answer:''}])
    function update(fn){setTurns(prev=>[...prev.slice(0,-1),{...prev.at(-1),...fn(prev.at(-1))}])}
    try{
      await stream((recruiter?prefix:'')+question,controller.signal,event=>{
        if(event.type==='text')update(t=>({answer:t.answer+event.text}))
        if(event.type==='suggestions')update(()=>({suggestions:event.data}))
        if(event.type==='recruiter_analysis')update(()=>({analysis:event.data}))
      })
    }catch(e){
      update(()=>({error:controller.signal.aborted?'Response stopped.':e instanceof TypeError?'Unable to reach ARIES. Check your connection.':e.message}))
    }finally{request.current=null;setBusy(false)}
  }
  const empty=!turns.length
  const limit=8000-(job?prefix.length:0)
  return <>
    <header><div className="brand"><Mark/>ARIES</div>
      <nav><a href="https://portfolio-smoky-ten-72.vercel.app/" target="_blank" rel="noreferrer">Portfolio <Icon name="arrow"/></a>
      <button aria-label="Chat history" title="Chat history" onClick={()=>dialog.current.showModal()}><Icon name="history"/></button></nav>
    </header>
    <main className={empty?'welcome':'chat'}>
      {empty?<section>
        <div className="welcome-mark"><Mark/></div>
        <h1>Hey, I’m <span>ARIES.</span></h1>
        <p>Ask me about Lekhit’s skills, projects, and experience.</p>
      </section>:<div className="feed" ref={feed} onScroll={e=>{const el=e.currentTarget;follow.current=el.scrollHeight-el.scrollTop-el.clientHeight<90}}>
        {turns.map((t,i)=><article id={'turn'+i} key={i}>
          <div className="question">{t.question}</div>
          <div className="speaker"><Mark/> ARIES</div>
          <div className="answer"><Answer value={t.answer}/>{busy&&i===turns.length-1&&<span className="waiting">{t.answer?'▍':'Thinking…'}</span>}</div>
          {t.analysis&&<details><summary>Skill comparison</summary>{Object.entries(t.analysis).map(([k,v])=><p key={k}><strong>{k}</strong> · {Array.isArray(v)?v.join(', '):v}</p>)}</details>}
          {t.error&&<p role="alert">{t.error}</p>}
          {(!busy||i<turns.length-1)&&<div className="tools">{t.answer&&<button onClick={async()=>{try{await navigator.clipboard.writeText(t.answer);setCopied(i)}catch{setCopied('error'+i)}}}><Icon name="copy"/>{copied===i?'Copied':copied==='error'+i?'Copy failed':'Copy'}</button>}
          <button disabled={busy} onClick={()=>ask(t.question,t.recruiter)}>{t.error?'Retry':'Ask again'}</button></div>}
          {!busy&&i===turns.length-1&&t.suggestions?.map(q=><button className="follow" key={q} onClick={()=>ask(q)}>{q}<Icon name="arrow"/></button>)}
        </article>)}
      </div>}
      <div className="composer">
        <textarea ref={input} rows={1} aria-label={job?'Job description':'Message ARIES'} placeholder={job?'Paste a job description to compare skills…':'Ask about skills, projects, experience…'} value={draft} maxLength={limit} onChange={e=>setDraft(e.target.value)} onKeyDown={e=>{
          if(e.key==='Enter'&&!e.shiftKey&&!e.nativeEvent.isComposing){e.preventDefault();if(draft.length<=limit)ask(draft,job)}
        }}/>
        <div className="bar">
          <button className="mode" aria-pressed={job} onClick={()=>{setJob(!job);input.current.focus()}}><Icon name="work"/>Recruiter mode</button>
          {(job||draft.length>7500)&&<small>{draft.length}/{limit}</small>}
          <button className="send" aria-label={busy?'Stop response':'Send message'} disabled={!busy&&(!draft.trim()||draft.length>limit)} onClick={()=>busy?request.current?.abort():ask(draft,job)}><Icon name={busy?'stop':'send'}/></button>
        </div>
      </div>
      {empty&&<div className="prompts">{prompts.map(([icon,label,q])=><button key={icon} onClick={()=>ask(q)}><Icon name={icon}/>{label}</button>)}</div>}
    </main>
    <footer>ARIES can make mistakes. Verify important details.</footer>
    <dialog ref={dialog}><div className="bar"><h2>Chat history</h2><button aria-label="Close" onClick={()=>dialog.current.close()}><Icon name="close"/></button></div>
      {empty?<p>Your questions will appear here during this tab’s session.</p>:turns.map((t,i)=><button key={i} className="history" onClick={()=>{dialog.current.close();document.getElementById('turn'+i).scrollIntoView()}}>{t.question}</button>)}
    </dialog>
  </>
}
