export async function stream(message,signal,receive) {
  const response = await fetch('/chat/stream',{
    method:'POST', headers:{'Content-Type':'application/json',Accept:'application/x-ndjson'},
    body:JSON.stringify({message}),signal
  })
  if (!response.ok || !response.body) throw new Error('Could not start chat. Check the FastAPI server on port 8000.')
  let pending=''
  const reader=response.body.pipeThrough(new TextDecoderStream()).getReader()
  try {
    while(true){
      const {value,done}=await reader.read()
      const lines=(pending+(value??'')).split('\n')
      pending=done?'':lines.pop()
      for(const line of lines){
        if(!line.trim()) continue
        const event=JSON.parse(line)
        if(event.type==='done')return
        if(event.type==='error') throw new Error(event.status===429?'Rate limit reached. Try again shortly.':'ARIES could not complete this answer.')
        receive(event)
      }
      if(done)throw new Error('The connection closed before the answer finished.')
    }
  } finally { await reader.cancel().catch(()=>{}) }
}
