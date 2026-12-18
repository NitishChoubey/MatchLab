import {$,node,pair,api} from './ui.js'
export async function report(){
  const data=await api('report')
  const grid=node('div','','grid')
  const variants={baseline:'Résumé only',filtered:'Rules only + résumé',personalized:'With career intent'}
  for(const [key,name] of Object.entries(variants)){
    const panel=node('div','','panel')
    panel.append(node('h2',name))
    for(const [m,label] of Object.entries({precision:'Precision@3',ndcg:'NDCG@3',violation:'Rule violations ↓'})){
      const n=(100*data.summary[key][m]).toFixed(1)+'%'
      const track=node('div','','track')
      const bar=node('div')
      bar.style.width=n
      track.append(bar)
      panel.append(pair(node('span',label),node('b',n)),track)
    }
    grid.append(panel)
  }
  const root=$('evaluation')
  root.replaceChildren(node('small','SAVED BENCHMARK / SYNTHETIC DATA'),node('h1','Ranking quality'),
    node('p','Eight career changes and four same-career controls. Each method returns up to three jobs per scenario.'),
    grid,node('p','Median local comparison: '+data.median_ms+' ms after index creation. This small demonstration does not predict production performance.'))
  const cases=await api('cases')
  data.cases.forEach((row,i)=>{
    const details=node('details','','panel')
    details.append(node('summary',row.name),node('p',cases[i].prefs.goal),
      node('p','Relevant IDs: '+Object.keys(cases[i].labels).join(', ')))
    for(const [key,name] of Object.entries(variants))details.append(pair(node('span',name),node('strong',row[key].ids.join(', '))))
    root.append(details)
  })
}
