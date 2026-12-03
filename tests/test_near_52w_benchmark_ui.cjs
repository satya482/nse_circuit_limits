// Execute the actual embedded renderer against a small DOM adapter, using real data.
// Native Chrome is used separately for visual and accessibility inspection.
const fs = require('node:fs');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const html = fs.readFileSync(process.argv[2] || 'dashboard/near_52w_benchmark.html', 'utf8');
let viewportWidth = 1200;
class Element {
  constructor(tag) { this.tagName = tag; this.children = []; this.attrs = {}; this.dataset = {}; this.style = {}; this.events = {}; this.clientWidth = viewportWidth; this.textContent = ''; }
  setAttribute(k,v) { this.attrs[k] = String(v); if(k.startsWith('data-')) this.dataset[k.slice(5)] = String(v); }
  append(...items) { for(const item of items) { item.parent = this; this.children.push(item); } }
  prepend(item) { item.parent=this; this.children.unshift(item); }
  replaceChildren() { this.children = []; }
  remove() { this.parent.children = this.parent.children.filter(c=>c!==this); }
  addEventListener(event, fn) { this.events[event] = fn; }
  querySelectorAll(selector) {
    const found=[];
    const match=e=>selector==='[data-series]'?e.dataset.series!=null:selector.startsWith('.')?e.className===selector.slice(1):e.tagName===selector;
    const walk=e=>{for(const child of e.children){if(match(child))found.push(child);walk(child);}};
    walk(this);return found;
  }
  querySelector(selector) { return this.querySelectorAll(selector)[0] || null; }
}
const nodes = new Map();
for(const id of ['chart-data','metadata','view','period','range','explanation','panels','tooltip'])nodes.set(id,new Element('div'));
nodes.get('chart-data').textContent=html.match(/<script id="chart-data" type="application\/json">([\s\S]*?)<\/script>/)[1];
const document={getElementById:id=>nodes.get(id),createElement:tag=>new Element(tag),createElementNS:(_,tag)=>new Element(tag),createTextNode:text=>Object.assign(new Element('#text'),{textContent:text})};
const context=vm.createContext({document,window:{addEventListener(){}},console,setTimeout,clearTimeout,innerWidth:1200,innerHeight:800});
const script=html.match(/<script>\s*([\s\S]*?)<\/script>/)[1];
vm.runInContext(script,context);
function run(code){return vm.runInContext(code,context);}
let labelCount=0;
for(const view of ['performance','relative'])for(const period of ['1M','3M','6M','1Y']){
  run(`state.view=${JSON.stringify(view)};state.period=${JSON.stringify(period)};render();`);
  for(const section of nodes.get('panels').children){
    const svg=section.querySelector('svg');if(!svg)continue;
    const labels=svg.children.filter(c=>c.tagName==='g'&&c.dataset.hit).map(g=>g.querySelector('text'));
    const positions=labels.map(t=>Number(t.attrs.y)).sort((a,b)=>a-b);
    assert.ok(positions.every(y=>y>=30&&y<=Number(svg.attrs.height)-40),'Endpoint labels must fit inside the SVG');
    for(let i=1;i<positions.length;i++)assert.ok(positions[i]-positions[i-1]>=19.99,'Endpoint labels must not overlap');
    const bucket=section.children[0].textContent;
    const expected=run(`DATA.buckets[${JSON.stringify(bucket)}].filter(s=>chosen.has(s)&&!DATA.periods[state.period].stocks[s].reason).length+1`);
    assert.equal(labels.length,expected,'Every selected eligible stock plus benchmark must have a label');
    labelCount+=labels.length;
  }
}
run("state.period='3M';state.view='performance';render();");
let section=nodes.get('panels').children.find(s=>run(`DATA.buckets[${JSON.stringify(s.children[0].textContent)}].length>0`));
const bucket=section.children[0].textContent;
const stock=run(`DATA.buckets[${JSON.stringify(bucket)}][0]`);
run(`state.pin[${JSON.stringify(bucket)}]=${JSON.stringify(stock)};chosen.delete(${JSON.stringify(stock)});renderBucket(${JSON.stringify(bucket)});`);
assert.equal(run(`state.pin[${JSON.stringify(bucket)}]`),null,'Removing the pinned stock must release the highlight');
let controls=section.children.find(c=>c.className==='panel-controls');
controls.children.find(c=>c.textContent==='Clear').onclick();
assert.equal(section.querySelector('svg').querySelectorAll('text').filter(t=>t.textContent.includes('Nifty MidSmallcap')).length,1);
assert.equal(run(`DATA.buckets[${JSON.stringify(bucket)}].some(s=>chosen.has(s))`),false);
run("state.view='relative';state.period='1M';render();");
assert.equal(run(`DATA.buckets[${JSON.stringify(bucket)}].some(s=>chosen.has(s))`),false,'Selection persists across view/period changes');
controls=section.children.find(c=>c.className==='panel-controls');
controls.children.find(c=>c.textContent==='Select all').onclick();
let table=section.querySelector('table');
const stockReturnHeader=table.querySelectorAll('th')[1];stockReturnHeader.children[0].onclick();
table=section.querySelector('table');
assert.equal(table.querySelectorAll('th')[1].attrs['aria-sort'],'ascending');
table.querySelectorAll('th')[1].children[0].onclick();
table=section.querySelector('table');
assert.equal(table.querySelectorAll('th')[1].attrs['aria-sort'],'descending');
const returns=table.querySelector('tbody').children.map(row=>parseFloat(row.children[1].textContent));
for(let i=1;i<returns.length;i++)if(Number.isFinite(returns[i]))assert.ok(returns[i-1]>=returns[i]);
controls=section.children.find(c=>c.className==='panel-controls');
controls.children[0].value='NO_SUCH_SYMBOL';controls.children[0].oninput();
assert.equal(section.querySelector('tbody').children[0].children[0].textContent,'No symbols match this search.');
// Narrow viewport must keep the chart internally scrollable, not remove labels.
viewportWidth=375;
run('render();');
for(const section of nodes.get('panels').children){const svg=section.querySelector('svg');if(svg)assert.equal(Number(svg.attrs.width),780);}
console.log(`UI checks passed: ${labelCount} endpoint labels across 8 period/view combinations; pin reset, clear/select, persistence, sorting and search.`);
