export const $ = id => document.getElementById(id)
export function node(tag, text='', cls=''){
  const el=document.createElement(tag)
  el.textContent=text
  el.className=cls
  return el
}
export async function api(url, data, method){
  const file=data instanceof FormData
  const result=await fetch('/api/'+url,{
    method: method || (data?'POST':'GET'),
    headers:file?{}:{'Content-Type':'application/json'},
    body:file?data:JSON.stringify(data)
  })
  if(!result.ok){
    const error=await result.json().catch(()=>({}))
    throw Error(typeof error.detail==='string'?error.detail:
      error.detail?.[0]?.msg || 'Request failed. Check the local server.')
  }
  return result.json()
}
export const status = message => $('status').textContent=message
export const pair=(left,right)=>{
  const row=node('div','','row')
  row.append(left,right)
  return row
}
