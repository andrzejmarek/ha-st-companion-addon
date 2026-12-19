import test from 'node:test'
import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
import {runInNewContext} from 'node:vm'
const script=readFileSync(new URL('../st_companion/frontend.js',import.meta.url),'utf8')
const filter=script.slice(script.indexOf('for(const form'),script.indexOf('const icons='))
test('empty Web Awesome input never blocks filter startup or subsequent scripts',()=>{
 const rows=['0 lx','18 lx',''].map((textContent,i)=>{
   const box={checked:i===0}
   return {textContent,box,dataset:{empty:i===2?'1':'0'},querySelector:()=>box}
 })
 const fields={'.query':{value:null},'.only':{checked:false},'.empty':{checked:false},output:{}}
 const handlers={}
 const form={querySelector:s=>fields[s],querySelectorAll:s=>s==='tbody tr'?rows:[],addEventListener:(k,fn)=>handlers[k]=fn}
 runInNewContext(filter,{lang:"pl",document:{querySelectorAll:()=>[form]}})
 assert.equal(fields.output.textContent,'Widoczne 3 / 3 · Wybrane 1')
 fields['.only'].checked=true
 handlers.change()
 assert.deepEqual(rows.map(row=>row.hidden),[false,true,true])
 fields['.only'].checked=false
 fields['.query'].value='18'
 handlers.input()
 assert.deepEqual(rows.map(row=>row.hidden),[true,false,true])
 fields['.query'].value=undefined
 fields['.empty'].checked=true
 handlers.change()
 assert.deepEqual(rows.map(row=>row.hidden),[false,false,true])
})
