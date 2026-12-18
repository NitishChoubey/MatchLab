import {$,api,status,node} from './ui.js'
import {prefs,apply} from './profile.js'
function show(rows){
  $('history').replaceChildren(...rows.map(r=>{
    const button=node('button','#'+r.revision+' · '+(r.prefs.goal||r.prefs.mode))
    button.onclick=()=>apply(r.prefs)
    return button
  }))
}
export function preferences(){
  api('history').then(show).catch(e=>status(e.message))
  $('save').onclick=()=>api('history',prefs()).then(show).catch(e=>status(e.message))
  $('clear').onclick=()=>{
    if(confirm('Delete all saved preferences?'))api('history',undefined,'DELETE').then(show).catch(e=>status(e.message))
  }
  $('propose').onclick=async()=>{
    try{
      const p=await api('propose',{message:$('message').value,prefs:prefs()})
      if(confirm('Apply this proposal to the form?\n'+JSON.stringify(p,null,2)))apply(p)
    }catch(e){status(e.message)}
  }
}
