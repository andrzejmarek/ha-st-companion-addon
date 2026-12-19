import test from 'node:test'
import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
import {runInNewContext} from 'node:vm'

const dir=new URL('../st_companion/',import.meta.url)
const english=JSON.parse(readFileSync(new URL('en.json',dir)))
const script=readFileSync(new URL('language.js',dir),'utf8')
  .replace("import english from './en.json'",'').replaceAll('export ','')
function setup({saved,ha,browser=['pl-PL'],standalone=false,blocked=false}={}){
 const window={}
 const handlers={}
 const select={addEventListener:(k,fn)=>handlers[k]=fn}
 const document={documentElement:{lang:'pl'},querySelector:()=>select,querySelectorAll:()=>[]}
 const ctx={english,window,document,navigator:{languages:browser},saved,handlers,select,
   localStorage:{getItem:()=>ctx.saved,setItem:(_,v)=>ctx.saved=v,removeItem:()=>delete ctx.saved},
   sessionStorage:{getItem:()=>null},location:{reload:()=>ctx.reloaded=true}}
 ctx.parent=standalone?window:{get document(){if(blocked)throw Error();return {documentElement:{lang:ha}}}}
 runInNewContext(script+'\nlanguageSelect()',ctx)
 ctx.lang=document.documentElement.lang
 return ctx
}
test('HA language precedes browser and respects explicit choice',()=>{
 assert.equal(setup({ha:'en-GB'}).lang,'en')
 assert.equal(setup({ha:'en',saved:'pl'}).lang,'pl')
 assert.equal(setup({ha:'pl-PL',saved:'en'}).lang,'en')
})
test('unavailable HA, unsupported locale and standalone pages use browser preferences',()=>{
 assert.equal(setup({blocked:true,browser:['de','pl-PL']}).lang,'pl')
 assert.equal(setup({ha:'de',browser:['pl']}).lang,'pl')
 assert.equal(setup({standalone:true,browser:['en-US']}).lang,'en')
 assert.equal(setup({ha:'de',browser:['fr']}).lang,'en')
})
test('selector supports explicit choices and clearing the override',()=>{
 const ui=setup({ha:'pl'})
 assert.equal(ui.select.options.map(o=>o.value).join(','),'auto,pl,en')
 ui.handlers.selected({detail:{value:'en'}})
 assert.equal(ui.saved,'en')
 assert.ok(ui.reloaded)
 const en=setup({saved:'en'})
 assert.equal(en.select.options[0].label,'Automatic')
 en.handlers.selected({detail:{value:'auto'}})
 assert.equal(en.saved,undefined)
})
test('device prefixes and values follow the interface language',()=>{
 const pl=setup({ha:'pl'})
 const en=setup({ha:'en'})
 assert.equal(pl.deviceTitle('Light Sensor - TV Salon'),'Czujnik światła TV Salon')
 assert.equal(pl.deviceTitle('Salon - Light Sensor - TV'),'Salon - Light Sensor - TV')
 assert.equal(en.deviceTitle('Sound Sensor - TV'),'Sound Sensor - TV')
 assert.equal(en.tr('Bawełna · Pościel · 1400 obr./min'),'Cotton · Bedding · 1400 rpm')
 assert.equal(en.tr('Table_02_Course_FF'),'Table_02_Course_FF')
})
