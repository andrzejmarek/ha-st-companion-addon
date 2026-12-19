import '@home-assistant/webawesome/dist/styles/themes/default.css'
import './ha-controls.js'
import './ha-theme.css'
import './theme.css'
import {
 mdiToggleSwitchOutline,mdiGestureTapButton,mdiFormDropdown,mdiPound,mdiCast,mdiChevronRight,
 mdiArrowLeft,mdiRefresh,mdiCloudOutline,mdiLightbulbOutline,mdiVolumeHigh,mdiStove,mdiDishwasher,
 mdiWashingMachine,mdiTumbleDryer,mdiTelevision,mdiPower,mdiDevices,mdiAccessPointNetwork,
 mdiTune,mdiCogOutline,mdiChartTimelineVariant,mdiFormatListBulleted,mdiRemote,mdiMagnify,
 mdiThermometer,mdiTimerOutline,mdiDoor,mdiLockOutline,mdiBrightness6,
 mdiSoundbar,mdiClockOutline,mdiPlaylistCheck,mdiProgressClock,mdiFlashOutline,mdiVideoInputHdmi
} from '@mdi/js'
import '@home-assistant/webawesome/dist/components/progress-bar/progress-bar.js'
import {lang,locale,tr,localize,languageSelect} from './language.js'
localize(document)
const dark=matchMedia('(prefers-color-scheme: dark)')
const root=document.documentElement
// Safari may not enumerate inherited custom properties in computed style.
// Ask for the tokens declared by HA, including optional theme overrides.
const tokens=new Set(['--ha-card-background','--ha-card-border-radius','--ha-card-border-width',
 '--ha-card-border-color','--ha-card-box-shadow','--ha-card-header-font-size','--ha-card-header-color'])
for(const sheet of document.styleSheets){
 try{
   for(const rule of sheet.cssRules){
     if(!rule.style)continue
     for(const name of Array.from(rule.style))if(name.startsWith('--')&&!name.startsWith('--wa-'))tokens.add(name)
   }
 }catch{ /* Ignore inaccessible external stylesheets. */ }
}
function theme(){
 let night=dark.matches
 try{
   const host=parent.document.querySelector('home-assistant')
   if(host){
     const style=parent.getComputedStyle(host)
     if(['dark','light'].includes(style.colorScheme))night=style.colorScheme==='dark'
     else{
       const rgb=style.getPropertyValue('--primary-background-color').trim()
       if(/^#[0-9a-f]{6}$/i.test(rgb))night=parseInt(rgb.slice(3,5),16)<128
     }
     for(const name of tokens){
       const value=style.getPropertyValue(name).trim()
       if(root.style.getPropertyValue(name)!==value)root.style.setProperty(name,value)
     }
   }
 }catch{ /* Cross-origin Ingress uses the bundled Home Assistant theme. */ }
 root.classList.toggle('wa-dark',night)
}
theme()
dark.addEventListener('change',theme)
try{
 const observer=new MutationObserver(theme)
 for(const el of [parent.document.querySelector('home-assistant'),parent.document.documentElement,parent.document.body]){
   if(el&&el.ownerDocument!==document)observer.observe(el,{attributes:true,attributeFilter:['style','class']})
 }
}catch{ /* Cross-origin embedding. */ }

// HA input wraps its form control inside a shadow root. Mirror its value at submit.
document.addEventListener('submit',e=>{
 for(const field of e.target.querySelectorAll('ha-input[name]')){
   if(field.checkValidity && !field.checkValidity()){
     e.preventDefault();e.stopImmediatePropagation();field.focus();return
   }
   let hidden=field.nextElementSibling
   if(!hidden?.hasAttribute('data-mirror')){
     hidden=document.createElement('input')
     hidden.type='hidden';hidden.dataset.mirror='';field.after(hidden)
   }
   hidden.name=field.getAttribute('name')
   hidden.value=field.value??''
 }
},true)
for(const field of document.querySelectorAll('select')){
 const group=document.createElement('ha-select')
 group.label=field.getAttribute('aria-label')||field.parentElement.firstChild?.textContent||tr('Wybierz')
 group.options=Array.from(field.options,option=>({label:option.textContent,value:option.value}))
 group.value=field.value
 group.required=field.required
 group.addEventListener('selected',e=>{
   field.value=e.detail.value??''
   group.value=field.value
   field.dispatchEvent(new Event('change',{bubbles:true}))
 })
 field.addEventListener('invalid',()=>group.focus())
 field.classList.add('a11y-select')
 field.tabIndex=-1
 field.setAttribute('aria-hidden','true')
 field.after(group)
}
for(const form of document.querySelectorAll('.picker')){
 const rows=[...form.querySelectorAll('tbody tr')]
 const find=s=>form.querySelector(s)
 function filter(){
   const q=String(find('.query').value ?? '').toLowerCase().trim()
   let total=0,shown=0
   for(const row of rows){
     const checked=row.querySelector('ha-checkbox')?.checked
     if(checked)total++
     row.hidden=(find('.empty').checked&&row.dataset.empty==='1')||(find('.only').checked&&!checked)||!row.textContent.toLowerCase().includes(q)
     if(!row.hidden)shown++
   }
   find('output').textContent=(lang==='pl'?'Widoczne ':'Shown ')+shown+' / '+rows.length+(lang==='pl'?' · Wybrane ':' · Selected ')+total
 }
 form.addEventListener('input',filter)
 form.addEventListener('change',filter)
 form.querySelectorAll('[data-mark]').forEach(btn=>btn.onclick=()=>{
   for(const row of rows)if(!row.hidden){
     const box=row.querySelector('ha-checkbox')
     if(box)box.checked=btn.dataset.mark==='yes'
   }
   filter()
 })
 filter()
}
const icons={
 switch:mdiToggleSwitchOutline,button:mdiGestureTapButton,select:mdiFormDropdown,number:mdiPound,
 media_player:mdiCast,next:mdiChevronRight,back:mdiArrowLeft,refresh:mdiRefresh,cloud:mdiCloudOutline,
 light:mdiLightbulbOutline,lamp:mdiLightbulbOutline,audio:mdiVolumeHigh,oven:mdiStove,dishwasher:mdiDishwasher,
 washer:mdiWashingMachine,dryer:mdiTumbleDryer,tv:mdiTelevision,power:mdiPower,other:mdiDevices,hub:mdiAccessPointNetwork,
 devices:mdiDevices,selection:mdiTune,settings:mdiCogOutline,health:mdiChartTimelineVariant,
 attributes:mdiFormatListBulleted,commands:mdiRemote,search:mdiMagnify,temperature:mdiThermometer,
 target:mdiThermometer,remaining:mdiTimerOutline,door:mdiDoor,child_lock:mdiLockOutline,
 illuminance:mdiBrightness6,brightness:mdiBrightness6,soundbar:mdiSoundbar,volume:mdiVolumeHigh,
 detected:mdiVolumeHigh,listening:mdiVolumeHigh,sound:mdiVolumeHigh,end:mdiClockOutline,remote:mdiRemote,
 mode:mdiProgressClock,phase:mdiProgressClock,program:mdiPlaylistCheck,watts:mdiFlashOutline,source:mdiVideoInputHdmi
}
function decorate(root){
 for(const el of root.querySelectorAll('[data-icon]')){
   const svg=el
   svg.setAttribute('path',icons[el.dataset.icon]||icons.other)
 }
 for(const field of root.querySelectorAll('time')){
   const d=new Date(field.textContent)
   if(Number.isFinite(+d)){
     field.title=d.toLocaleString(locale)
     field.textContent=field.classList.contains('clock')&&d.toDateString()===new Date().toDateString()?d.toLocaleTimeString(locale):field.title
   }
 }
}
decorate(document)
const narrow=matchMedia('(max-width: 760px)')
function layout(){
 for(const tab of document.querySelectorAll('ha-tab')){
   tab.narrow=narrow.matches
   const label=tab.parentElement.getAttribute('aria-label')
   tab.name=narrow.matches&&['Wybór urządzeń','Device selection'].includes(label)?(lang==='pl'?'Wybór':'Select'):label
 }
}
layout()
narrow.addEventListener('change',layout)
let edited=false
document.addEventListener('input',e=>{if(e.target.closest('form'))edited=true})
document.addEventListener('change',e=>{if(e.target.closest('form'))edited=true})
languageSelect()
const search=document.querySelector('#search')
if(search)search.addEventListener('input',()=>{
 for(const row of document.querySelectorAll('.device'))row.hidden=!row.textContent.toLowerCase().includes(String(search.value ?? '').trim().toLowerCase())
})
document.querySelector('[aria-current]')?.scrollIntoView({block:'nearest',inline:'nearest'})
let sending=false
document.addEventListener('submit',e=>{
 if(sending){e.preventDefault();return}
 sending=true
 const btn=e.target.querySelector('ha-button[type=submit]')
 if(btn)btn.loading=true
})
window.addEventListener('pageshow',()=>{sending=false;document.querySelectorAll('ha-button[loading]').forEach(x=>x.loading=false)})
const login = document.querySelector('[data-until]')
if(login){
 const remaining = document.querySelector('#login-time')
 function countdown(){
   const seconds = Math.max(0,Number(login.dataset.until)-Math.floor(Date.now()/1000))
   remaining.textContent = Math.floor(seconds/60)+':'+String(seconds%60).padStart(2,'0')
   if(seconds>0)setTimeout(countdown,1000)
   else if(!sending)setTimeout(()=>location.reload(),1500)
 }
 countdown()
 window.addEventListener('pagehide',()=>{
   login.querySelectorAll('[name=url]').forEach(field=>field.value='')
 })
}
let pending=false
async function syncLive(){
 if(document.hidden||pending||sending||document.activeElement?.closest('[data-live]'))return
 pending=true
 try{
  const res=await fetch(location.href,{cache:'no-store',signal:AbortSignal.timeout(8000)})
  if(!res.ok)throw Error()
  const page=new DOMParser().parseFromString(await res.text(),'text/html')
  const live=page.querySelector('[data-live]')
  if(!page.querySelector('main'))throw Error()
  if(document.querySelector('#busy') && !page.querySelector('#busy')){
    if(!edited&&!sending){location.reload();return}
    document.querySelector('#busy').remove()
  }
  if(live&&!sending&&!document.activeElement?.closest('[data-live]')){
    if(!document.querySelector('[data-live]')){if(!edited)location.reload();return}
    localize(live)
    decorate(live)
    const previous=document.querySelector('[data-live]')
    const expanded=new Set([...previous.querySelectorAll('details[open][data-entry]')].map(el=>el.dataset.entry))
    for(const entry of live.querySelectorAll('details[data-entry]'))entry.open=expanded.has(entry.dataset.entry)
    previous.replaceWith(live)
    document.querySelector('#lost')?.remove()
  }else if(page.querySelector('[name=url]'))location.reload()
 }catch{
  if(!document.querySelector('#lost')){
    const error=document.createElement('ha-alert')
    error.setAttribute('alert-type','warning')
    error.id='lost';error.textContent=lang==='en'?'Connection to the app lost. Readings may be stale.':'Brak połączenia z dodatkiem. Widoczne dane mogą być nieaktualne.'
    document.querySelector('main').prepend(error)
  }
 }finally{pending=false}
}
if(document.querySelector('[data-live],#busy')){
 const repeat=()=>setTimeout(async()=>{await syncLive();repeat()},document.querySelector('#busy')?1200:30000)
 repeat()
 document.addEventListener('visibilitychange',()=>{if(!document.hidden)syncLive()})
}

// Only reconcile registry IDs. Keep edited selections, filters and scroll position intact.
const picker=document.querySelector('.picker')
if(picker){
 let attempts=0
 const pendingIds=()=>[...picker.querySelectorAll('[data-attribute]')].filter(el=>el.textContent===tr('Oczekuje na HA'))
 async function syncIds(){
   if(!pendingIds().length||attempts>=10||sending)return
   if(!document.hidden){
     attempts++
     try{
       const url=new URL(location.href)
       url.searchParams.delete('result')
       const res=await fetch(url,{cache:'no-store',signal:AbortSignal.timeout(8000)})
       if(res.ok){
         const page=new DOMParser().parseFromString(await res.text(),'text/html')
         localize(page)
         const ids=new Map([...page.querySelectorAll('[data-attribute]')].map(e=>[e.dataset.attribute,e.textContent]))
         for(const el of pendingIds()){
           const id=ids.get(el.dataset.attribute)
           if(id)el.textContent=id
         }
         picker.dispatchEvent(new Event('input'))
       }
     }catch{ /* Network or Core restart. The next local check can recover. */ }
   }
   if(attempts===10)for(const el of pendingIds())el.textContent=lang==='en'?'No response from HA. Check the integration.':'Brak potwierdzenia z HA. Sprawdź integrację.'
   else setTimeout(syncIds,10000)
 }
 if(pendingIds().length)setTimeout(syncIds,10000)
}

// Keep the one-time pairing code in this tab only, never in URLs or local storage.
const create=document.querySelector('#pair-create')
if(create){
 const group=document.querySelector('#pair-result')
 const field=group.querySelector('input')
 const message=document.querySelector('#pair-message')
 let expiry
 function clearCode(){
   clearTimeout(expiry)
   group.hidden=true
   field.value=''
   message.textContent=''
 }
 window.addEventListener('pagehide',clearCode)
 create.addEventListener('click',async()=>{
   create.disabled=true
   clearCode()
   try{
     const reply=await fetch('./',{method:'POST',headers:{'X-ST-Pair':'1'},
       body:new URLSearchParams({action:'pair',csrf:create.dataset.csrf}),
       cache:'no-store',redirect:'error',signal:AbortSignal.timeout(8000)})
     if(!reply.ok)throw Error()
     const code=await reply.text()
     if(!/^(?:local|[0-9a-f]{8})-st-companion\.[A-Za-z0-9_-]{43}=$/.test(code))throw Error()
     field.value=code
     group.hidden=false
     expiry=setTimeout(()=>{clearCode();message.textContent=tr('Kod wygasł. Wygeneruj nowy.')},300000)
   }catch{message.textContent=tr('Nie udało się wygenerować kodu.')}
   finally{create.disabled=false}
 })
 document.querySelector('#pair-copy').addEventListener('click',async()=>{
   field.focus()
   field.select()
   try{
     if(navigator.clipboard)await navigator.clipboard.writeText(field.value)
     else if(!document.execCommand('copy'))throw Error()
     message.textContent=tr('Skopiowano kod.')
   }catch{message.textContent=tr('Skopiuj zaznaczony kod.')}
 })
}
