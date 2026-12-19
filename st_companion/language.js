import english from './en.json'

const pref='st_companion.language'
const languages={
 pl:{name:'Polski',locale:'pl-PL',messages:{}},
 en:{name:'English',locale:'en-GB',messages:english}
}
const supported=code=>Object.hasOwn(languages,code)
function preference(){
 try{
   const value=localStorage.getItem(pref)
   if(supported(value))return value
 }catch{}
 return 'auto'
}
function detect(){
 const candidates=[]
 try{
   if(parent!==window)candidates.push(parent.document.documentElement.lang)
 }catch{}
 candidates.push(...(navigator.languages||[]),navigator.language)
 for(const tag of candidates){
   const code=tag?.toLowerCase().split(/[-_]/)[0]
   if(supported(code))return code
 }
 return 'en'
}
const selection=preference()
export const lang=selection==='auto'?detect():selection
export const {locale,messages}=languages[lang]
document.documentElement.lang=lang

// Translate interface text only. Never rewrite form values, device labels,
// identifiers, capability names, command JSON or raw SmartThings attributes.
const terms=Object.keys(messages).sort((a,b)=>b.length-a.length)
const escapeRE=s=>s.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')
const phrase=new RegExp('(?<![\\p{L}\\p{N}_])('+terms.map(escapeRE).join('|')+')(?![\\p{L}\\p{N}_])','gu')
export function tr(s){
 return lang==='pl'?s:s.replace(phrase,key=>messages[key])
}
// Translate only SmartThings-generated prefixes. Preserve the user's device name.
const prefixes={'Light Sensor - ':'Czujnik światła ', 'Sound Sensor - ':'Czujnik dźwięku ', 'Hub - ':'Hub '}
export function deviceTitle(value){
 if(lang!=='pl')return value
 for(const [prefix,label] of Object.entries(prefixes)){
   if(value.startsWith(prefix))return label+value.slice(prefix.length)
 }
 return value
}
export function localize(root){
 if(lang==='pl'){
   for(const el of root.querySelectorAll('span[data-device-title]')){
     if(!el.children.length)el.textContent=deviceTitle(el.textContent)
   }
   for(const el of root.querySelectorAll('ha-switch[name=id][aria-label]')){
     el.setAttribute('aria-label',deviceTitle(el.getAttribute('aria-label')))
   }
   return
 }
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
export function languageSelect(){
 const select=document.querySelector('#language')
 if(!select)return
 select.options=[{value:'auto',label:tr('Automatycznie')},
    ...Object.entries(languages).map(([value,{name}])=>({value,label:name}))]
 select.value=selection
 select.addEventListener('selected',event=>{
   const value=event.detail.value
   if(value!=='auto'&&!supported(value))return
   if(value===selection)return
   // Only numeric polling fields can be restored. Never cache codes or account data.
   const inputs=[...document.querySelectorAll('form ha-input[type=number][name]')]
   const dirty=inputs.filter(field=>String(field.value)!==field.getAttribute('value'))
   try{
     if(dirty.length){
       sessionStorage.setItem(pref+'.draft',JSON.stringify(dirty.map(f=>[f.getAttribute('name'),f.value])))
     }
     if(value==='auto')localStorage.removeItem(pref)
     else localStorage.setItem(pref,value)
     location.reload()
   }catch{
     select.value=selection
     select.helper=tr('Nie udało się zapisać ustawień.')
   }
 })
 try{
   const draft=sessionStorage.getItem(pref+'.draft')
   if(!draft)return
   sessionStorage.removeItem(pref+'.draft')
   const values=new Map(JSON.parse(draft))
   for(const field of document.querySelectorAll('form ha-input[type=number][name]')){
     const name=field.getAttribute('name')
     if(values.has(name)){
       field.value=values.get(name)
       field.dispatchEvent(new Event('input',{bubbles:true}))
     }
   }
 }catch{}
}
