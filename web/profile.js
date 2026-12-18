import {$,api,status} from './ui.js'
const items=id=>$(id).value.split(',').map(x=>x.trim()).filter(Boolean)
export function prefs(){
  return {goal:$('goal').value,cities:items('cities'),exclude:items('exclude'),
    mode:$('mode').value,minimum:Number($('minimum').value)}
}
export function apply(p){
  for(const key of ['goal','cities','exclude','mode','minimum']){
    $(key).value=Array.isArray(p[key])?p[key].join(', '):p[key]??(key==='mode'?'any':key==='minimum'?0:'')
  }
  $('matches').replaceChildren()
  status('Review the profile and compare again.')
}
export async function profiles(run){
  const cases=await api('cases')
  cases.forEach((c,i)=>$('scenario').add(new Option(c.name,i)))
  $('scenario').onchange=()=>{
    const c=cases[$('scenario').value]
    $('resume').value=c.resume
    apply(c.prefs)
    run()
  }
  $('upload').onclick=()=>$('pdf').click()
  $('pdf').onchange=async()=>{
    const file=$('pdf').files[0]
    if(!file)return
    const form=new FormData()
    form.append('file',file)
    try{
      $('resume').value=(await api('pdf',form)).text
      $('matches').replaceChildren()
      status('Review extracted text and update filters before comparing.')
    }catch(e){status(e.message)}
    $('pdf').value=''
  }
  $('scenario').onchange()
}
