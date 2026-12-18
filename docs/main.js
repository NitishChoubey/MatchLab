import {$,api,status} from './ui.js'
import {profiles,prefs} from './profile.js'
import {render} from './results.js'
import {preferences} from './preferences.js'
import {report} from './report.js'
let request=0
const snapshot=()=>JSON.stringify({resume:$('resume').value,prefs:prefs(),k:5})
async function run(){
  const token=++request, current=snapshot()
  $('matches').replaceChildren()
  status('Comparing roles… Custom text may take a moment to load MiniLM.')
  try{
    const data=await api('compare',JSON.parse(current))
    if(token!==request)return
    if(current!==snapshot())return status('Profile changed. Compare again.')
    status('')
    render(data)
  }catch(e){if(token===request)status(e.message)}
}
for(const key of ['resume','goal','mode','cities','exclude','minimum']){
  $(key).oninput=()=>{request++;$('matches').replaceChildren();status('Profile changed. Compare again.')}
}
function page(evaluation){
  $('workspace').hidden=evaluation
  $('evaluation').hidden=!evaluation
  $('search').classList.toggle('active',!evaluation)
  $('bench').classList.toggle('active',evaluation)
  if(evaluation)report().catch(e=>$('evaluation').textContent=e.message)
}
$('run').onclick=run
$('bench').onclick=()=>page(true)
$('search').onclick=()=>page(false)
preferences()
profiles(run).catch(e=>status(e.message))
