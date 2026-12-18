const catalog = fetch('./search.json').then(r=>r.json())
let model
async function embed(text){
  const {pipeline,env}=await import('https://cdn.jsdelivr.net/npm/@huggingface/transformers@3.7.2/dist/transformers.min.js')
  env.allowLocalModels=false
  env.backends.onnx.wasm.numThreads=1
  model ??= pipeline('feature-extraction','Xenova/all-MiniLM-L6-v2',{dtype:'q8'})
  const encoder=await model
  const parts=text.match(/[\s\S]{1,600}(?:\s|$)|[\s\S]{1,600}/g)
  const vector=new Float32Array(384)
  for(const part of parts){
    const output=await encoder(part,{pooling:'mean',normalize:true})
    output.data.forEach((x,i)=>vector[i]+=x)
  }
  const norm=Math.hypot(...vector)||1
  return vector.map(n=>n/norm)
}

async function similarities(text,db){
  if(Object.hasOwn(db.scores,text))return db.scores[text]
  try{
    const vector=await embed(text)
    return db.vectors.map(job=>job.reduce((sum,n,i)=>sum+n*vector[i],0))
  }catch(err){
    model=null
    throw Error('Could not load the browser model. Check network access to Hugging Face and jsDelivr, or select a demo profile.')
  }
}

async function compare({resume,prefs:p,k}){
  const db=await catalog
  if(resume.trim().length<2)throw Error('Add your experience before searching.')
  if(!Number.isInteger(p.minimum)||p.minimum<0)throw Error('Enter a non-negative monthly salary in whole rupees.')
  const past=await similarities(resume.trim(),db)
  const goal=p.goal.trim()?await similarities(p.goal.trim(),db):null
  const cities=p.cities.map(c=>c.toLowerCase())
  const rows=db.jobs.map((job,i)=>{
    const conflicts=[],unknown=[]
    if(p.mode==='remote'&&!job.remote)conflicts.push('Requires attendance')
    if(p.mode==='onsite'&&job.remote)conflicts.push('Remote role')
    if(!job.remote&&cities.length&&!cities.includes(job.city.toLowerCase()))conflicts.push('Outside selected cities')
    if(p.exclude.some(s=>job.title.toLowerCase().includes(s.toLowerCase())))conflicts.push('Excluded title')
    if(job.pay===null)unknown.push('Monthly pay undisclosed')
    else if(job.pay<p.minimum)conflicts.push('Below minimum pay')
    const hits=job.skills.filter(skill=>new RegExp('\\b'+skill+'\\b','i').test(resume))
    const gaps=job.skills.filter(skill=>!hits.includes(skill))
    const coverage=hits.length/job.skills.length
    const history=past[i],intent=goal?.[i]??null
    const score=goal?.length ? .25*history+.65*intent+.1*coverage : .8*history+.2*coverage
    return {job,history,intent,score,hits,gaps,conflicts,unknown}
  }).sort((a,b)=>b.history-a.history)
  return {baseline:rows.slice(0,k),personalized:rows.filter(r=>!r.conflicts.length)
    .sort((a,b)=>b.score-a.score).slice(0,k),rejected:rows.filter(r=>r.conflicts.length)}
}

async function pdf(file){
  if(file.size>3000000)throw Error('Choose a PDF under 3 MB.')
  const lib=await import('https://cdn.jsdelivr.net/npm/pdfjs-dist@4.10.38/build/pdf.min.mjs')
  lib.GlobalWorkerOptions.workerSrc='https://cdn.jsdelivr.net/npm/pdfjs-dist@4.10.38/build/pdf.worker.min.mjs'
  const doc=await lib.getDocument({data:await file.arrayBuffer(),isEvalSupported:false}).promise
  try{
    if(doc.numPages>8)throw Error('Choose up to eight pages.')
    let text=''
    for(let i=1;i<=doc.numPages;i++){
      const page=await doc.getPage(i)
      text+=(await page.getTextContent()).items.map(t=>t.str).join(' ')+'\n'
    }
    if(!text.trim()||text.length>20000)throw Error('Paste 2 to 20,000 characters of selectable text.')
    return {text:text.trim()}
  }finally{await doc.destroy()}
}

export async function api(url,data,method){
  if(url==='compare')return compare(data)
  if(url==='pdf')return pdf(data.get('file'))
  if(url==='history'){
    const key='matchlab.snapshots.v1'
    let rows=JSON.parse(localStorage.getItem(key)||'[]')
    if(method==='DELETE')rows=[]
    if(data)rows=[{revision:(rows[0]?.revision||0)+1,prefs:data},...rows].slice(0,10)
    if(data||method)localStorage.setItem(key,JSON.stringify(rows))
    return rows
  }
  if(['cases','report'].includes(url))return (await fetch('./'+url+'.json')).json()
  throw Error('Run the Python app for the optional assistant.')
}
