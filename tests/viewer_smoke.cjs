// Node 18+. Exercise the local server and UI logic with a minimal synthetic DOM.
const assert = require('node:assert/strict');
const vm = require('node:vm');
const base = 'http://127.0.0.1:8733';
const elements = {};
class Element {
  style = {};
  value = '';
  selectedIndex = 0;
  hidden = false;
  replaceChildren(...children) {
    this.selectedOptions=children;
    this.value=children.length?children[0].value:'';
  }
  append(){}
  click(){ return this.onclick(); }
  setAttribute(){}
}
const document = {
  getElementById: id => elements[id] ??= new Element(),
  createElement: () => new Element()
};
const local = new Map();
const ctx = {
  document, window:{}, performance, requestAnimationFrame(){},
  Option:class {constructor(text,value){this.text=text;this.value=String(value)}},
  fetch:path=>fetch(base+path), assert,
  localStorage:{getItem:k=>local.get(k),setItem:(k,v)=>local.set(k,v)}
};
(async()=>{
 const html=await (await fetch(base)).text();
 const js=html.split('<script>')[1].split('</script>')[0];
 const init=js.indexOf("get('/catalog').then");
 assert(init>0);
 vm.runInNewContext(js.slice(0,init),ctx);
 await vm.runInNewContext(`(async()=>{
 $('radius').value='2';$('stride').value='5';$('rate').value='1';$('filmBox').hidden=true;
 for(const [key,clockValue] of [['moz',530.37],['mia',74.17],['ind',3.97],['cle',511.41]]){
  await $(key).click();
  assert.equal(F[i].clock,clockValue);
  if(key==='mia'){
   assert.match($('parts').textContent,/Nowitzki gap: -0.11 ft from Bosh motion, -2.18 ft from Nowitzki motion/);
   assert.equal(A,i);assert.equal(B-A,15);
   assert.equal(ids[+$('second').value],1717);
   assert.match($('sensitivity').textContent,/24 of 25/);
   assert.match($('changeovers').textContent,/Pachulia → Nowitzki at 1:13.78/);
   $('review').click();tick(base+F[B].t+40);
   assert.equal(i,B);assert.equal(active,false);
   $('jumpA').click();assert.equal(i,A);
   $('radius').value='1';compare();assert.match($('sensitivity').textContent,/9 of 9/);
   $('radius').value='2';compare();
  }else assert.equal(A,null);
  const n=i;
  $('next').click();assert.equal(i,n+1);$('prev').click();assert.equal(i,n);
  const before=$('metrics').innerHTML;
  $('mx').click();$('my').click();assert.equal(before,$('metrics').innerHTML);
  for(let j=0;j<7;j++){
   $('metric').selectedIndex=j;graph();draw(i);assert.equal(series.length,F.length);
  }
  for(const stride of [1,3,5]){
   $('stride').value=stride;await $('stride').onchange();assert.equal(F[i].clock,clockValue);
  }
  if(key==='mia')assert.equal(A,n);
  $('setB').click();$('setA').click();assert($('review').disabled);
  go(0);$('setA').click();go(10);$('setB').click();
  assert.match($('sensitivity').textContent,/Allow more/);
  const note='Synthetic test';$('note').value=note;$('save').click();assert.equal(notes().at(-1).text,note);assert.equal(notes().at(-1).study.b,F[10].ms);
  go(0);$('play').click();tick(base+F[3].t+0.1);assert.equal(i,3);pause();
  go(F.length);assert.equal(i,F.length-1);
 }
 go(F.findIndex(f=>f.ms===anchor));assert.equal(target(),313);
 assert.equal((await fetch('/README.md')).status,404);
 })()`,ctx);
 console.log('Four bookmarks, graph, mirrors, step, rate, notes, clock and route checks passed');
})().catch(e=>{console.error(e);process.exitCode=1});
