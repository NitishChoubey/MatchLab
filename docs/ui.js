export const $ = id => document.getElementById(id)
export function node(tag, text='', cls=''){
  const el=document.createElement(tag)
  el.textContent=text
  el.className=cls
  return el
}
export {api} from './browser.js'
export const status = message => $('status').textContent=message
export const pair=(left,right)=>{
  const row=node('div','','row')
  row.append(left,right)
  return row
}
