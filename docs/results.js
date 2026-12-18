import {node,pair,$} from './ui.js'
function card(r,i,kind){
  const j=r.job, personal=kind==='personalized'
  const box=node('article','',personal?'good':'')
  box.append(pair(node('small','#'+(i+1)+' / '+j.id),node('strong',(personal?r.score:r.history).toFixed(3))),
    node('h3',j.title),node('div',j.company+' · '+(j.remote?'Remote':j.city),'meta'),
    node('p',j.description))
  if(j.pay!==null)box.append(node('span',j.pay?'₹'+j.pay.toLocaleString('en-IN')+' / mo':'Unpaid','badge'))
  for(const reason of [...r.conflicts,...r.unknown])box.append(node('span',reason,'badge warn'))
  const details=node('details')
  details.append(node('summary','Why this rank?'),node('p','Résumé cosine '+r.history.toFixed(3)+
    (personal && r.intent!==null?' · Goal cosine '+r.intent.toFixed(3):''),'meta'),
    node('p','Résumé mentions: '+(r.hits.join(', ')||'none'),'meta'),
    node('p','Unverified: '+(r.gaps.join(', ')||'none'),'meta'),
    node('p',personal?(r.intent===null?'80% résumé + 20% skill coverage':'65% goal + 25% résumé + 10% skill coverage'):'Sorted by résumé similarity alone.','meta'))
  box.append(details)
  return box
}
export function render(data){
  const wrap=node('div','','columns')
  for(const [key,name] of [['baseline','Résumé only'],['personalized','With career intent']]){
    const col=node('div')
    col.append(node('h2',name))
    data[key].forEach((r,i)=>col.append(card(r,i,key)))
    if(!data[key].length)col.append(node('p','No eligible roles. Review your filters.'))
    wrap.append(col)
  }
  const excluded=node('details')
  excluded.append(node('summary',data.rejected.length+' jobs excluded by your rules'))
  for(const r of data.rejected)excluded.append(node('p',r.job.id+' · '+r.job.title+' · '+r.conflicts.join(', ')))
  $('matches').replaceChildren(node('p','Scores measure ranking signals, not hiring probability.','note'),wrap,excluded)
}
