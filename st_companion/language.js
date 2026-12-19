import english from './en.json'

const pref='st_companion.language'
function detect(){
 try{
   const choice=localStorage.getItem(pref)
   if(['en','pl'].includes(choice))return choice
 }catch{}
 try{
   const ha=parent.document.documentElement.lang
   if(ha)return ha.startsWith('pl')?'pl':'en'
 }catch{}
 return navigator.language.startsWith('pl')?'pl':'en'
}
export const lang=detect()
export const locale=lang==='pl'?'pl-PL':'en-GB'
document.documentElement.lang=lang

// Translate interface text only. Never rewrite form values, device labels,
// identifiers, capability names, command JSON or raw SmartThings attributes.
const terms=Object.keys(english).sort((a,b)=>b.length-a.length)
const escapeRE=s=>s.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')
const phrase=new RegExp('(?<![\\p{L}\\p{N}_])('+terms.map(escapeRE).join('|')+')(?![\\p{L}\\p{N}_])','gu')
export function tr(s){
 return lang==='pl'?s:s.replace(phrase,key=>english[key])
}
export function localize(root){
 if(lang==='pl')return
 const walker=document.createTreeWalker(root,NodeFilter.SHOW_TEXT)
 const exclude='script,style,pre,time,tbody [data-raw]:not(:has([data-attribute])),[translate=no]'
 for(let node=walker.nextNode();node;node=walker.nextNode()){
   if(node.parentElement?.closest(exclude)||node.parentElement?.hasAttribute('data-raw'))continue
   const value=tr(node.data)
   if(value!==node.data)node.data=value
 }
 for(const el of root.querySelectorAll('[label],[header],[aria-label],[accessible-label],[title],[placeholder],ha-tab')){
   if(el.closest(exclude))continue
   for(const name of ['label','header','aria-label','accessible-label','title','placeholder',...(el.localName==='ha-tab'?['name']:[])]){
     if(el.hasAttribute(name))el.setAttribute(name,tr(el.getAttribute(name)))
   }
 }
}
export function languageButton(){
 const button=document.querySelector('#language')
 if(!button)return
 button.textContent=lang==='pl'?'English':'Polski'
 button.addEventListener('click',()=>{
   try{
     localStorage.setItem(pref,lang==='pl'?'en':'pl')
     location.reload()
   }catch{button.disabled=true}
 })
}
