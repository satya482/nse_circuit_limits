// Execute application code against DOM and TradingView API adapters using real data.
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
  getBoundingClientRect() { return {left:0,top:0}; }
  querySelectorAll(selector) {
    const found=[];
    const match=e=>selector==='[data-series]'?e.dataset.series!=null:selector.startsWith('.')?e.className===selector.slice(1):e.tagName===selector;
    const walk=e=>{for(const child of e.children){if(match(child))found.push(child);walk(child);}};
    walk(this);return found;
  }
  querySelector(selector) { return this.querySelectorAll(selector)[0] || null; }
}
const nodes = new Map();
for(const id of ['chart-data','metadata','grouping','view','period','range','explanation','panels','tooltip'])nodes.set(id,new Element('div'));
nodes.get('chart-data').textContent=html.match(/<script id="chart-data" type="application\/json">([\s\S]*?)<\/script>/)[1];
const document={getElementById:id=>nodes.get(id),createElement:tag=>new Element(tag),createElementNS:(_,tag)=>new Element(tag),createTextNode:text=>Object.assign(new Element('#text'),{textContent:text})};
const createdCharts=[];
const LightweightCharts={createChart(host,options){
  host.append(new Element('canvas'));
  const api={options,series:[],removed:false,
    addLineSeries(settings){
      const series={settings,points:[],setData(points){this.points=points;},applyOptions(options){Object.assign(this.settings,options);},
        priceToCoordinate(value){const values=api.series.flatMap(s=>s.points.map(p=>p.value));const lo=Math.min(...values)-2,hi=Math.max(...values)+2;return options.height-45-(value-lo)/(hi-lo)*(options.height-75);}};
      api.series.push(series);return series;
    },
    timeScale(){return {fitContent(){},subscribeVisibleLogicalRangeChange(fn){api.onRange=fn;}};},
    subscribeCrosshairMove(fn){api.onCrosshair=fn;},subscribeClick(fn){api.onClick=fn;},remove(){this.removed=true;}
  };createdCharts.push(api);return api;
}};
const context=vm.createContext({document,LightweightCharts,requestAnimationFrame:fn=>fn(),window:{addEventListener(){}},console,setTimeout,clearTimeout,innerWidth:1200,innerHeight:800});
const script=html.match(/<script>\s*([\s\S]*?)<\/script>/)[1];
vm.runInContext(script,context);
function run(code){return vm.runInContext(code,context);}
assert.equal(run('state.grouping'),'industry','Industry must be the default grouping');
assert.equal(run('state.period'),'1M','The dashboard must open on the 1M period');
let labelCount=0;
for(const grouping of ['industry','distance']){
 run(`state.grouping=${JSON.stringify(grouping)};rebuildSections();render();`);
for(const view of ['performance','relative'])for(const period of ['1M','3M','6M','1Y']){
  run(`state.view=${JSON.stringify(view)};state.period=${JSON.stringify(period)};render();`);
  for(const section of nodes.get('panels').children){
    const svg=section.querySelector('svg');if(!svg)continue;
    assert.ok(section.querySelector('canvas'),'TradingView host should render a canvas');
    const labels=svg.children.filter(c=>c.tagName==='g'&&c.dataset.series).map(g=>g.querySelector('text'));
    const positions=labels.map(t=>Number(t.attrs.y)).sort((a,b)=>a-b);
    assert.ok(positions.every(y=>y>=22&&y<=Number(svg.attrs.height)-36),'Endpoint labels must fit inside the SVG');
    for(let i=1;i<positions.length;i++)assert.ok(positions[i]-positions[i-1]>=19.99,'Endpoint labels must not overlap');
    const bucket=section.children[0].textContent;
    const expected=run(`groups()[${JSON.stringify(bucket)}].filter(s=>chosen.has(s)&&!DATA.periods[state.period].stocks[s].reason&&DATA.periods[state.period].stocks[s].difference>0).length+1`);
    assert.equal(labels.length,expected,'Every selected eligible stock plus benchmark must have a label');
    labelCount+=labels.length;
    // Each line run must match a contiguous sequence of valid values, never bridge a gap.
    const bucketLines=run(`charts.get(${JSON.stringify(bucket)}).lines`);
    for(const line of bucketLines)if(line.symbol!=='__benchmark')assert.ok(run(`DATA.periods[state.period].stocks[${JSON.stringify(line.symbol)}].difference>0`),'Chart must exclude tied and underperforming stocks');
    const listed=section.querySelector('tbody').querySelectorAll('input');
    for(const input of listed){const symbol=input.attrs['aria-label'].slice(5);assert.ok(run(`DATA.periods[state.period].stocks[${JSON.stringify(symbol)}].difference>0`),'Table must exclude tied, unavailable and underperforming stocks');}
    for(const line of bucketLines){
      assert.equal(line.series.flatMap(s=>s.points).length,line.values.filter(v=>v!=null).length);
      for(const series of line.series){
        assert.equal(series.settings.title,'','External labels must not create duplicate TradingView axis titles');
        const dates=run('DATA.periods[state.period].dates');
        const indices=series.points.map(p=>dates.indexOf(p.time));
        for(let i=1;i<indices.length;i++)assert.equal(indices[i]-indices[i-1],1,'Missing dates must split line runs');
      }
    }
  }
}
}
run("state.grouping='industry';state.period='3M';state.view='performance';rebuildSections();render();");
let section=nodes.get('panels').children.find(s=>run(`groups()[${JSON.stringify(s.children[0].textContent)}].some(s=>DATA.periods[state.period].stocks[s].difference>0)`));
const bucket=section.children[0].textContent;
const stock=run(`groups()[${JSON.stringify(bucket)}].find(s=>DATA.periods[state.period].stocks[s].difference>0)`);
run(`{
 const entry=charts.get(${JSON.stringify(bucket)}),line=entry.lines.find(l=>l.symbol===${JSON.stringify(stock)});
 const series=line.series[0];entry.api.onCrosshair({hoveredSeries:series,time:series.points[0].time,point:{x:50,y:100}});
 entry.api.onRange();
}`);
assert.equal(run(`charts.get(${JSON.stringify(bucket)}).focus`),stock,'A later label update must preserve crosshair hover highlighting');
run(`state.pin[${JSON.stringify(bucket)}]=${JSON.stringify(stock)};chosen.delete(${JSON.stringify(stock)});renderBucket(${JSON.stringify(bucket)});`);
assert.equal(run(`state.pin[${JSON.stringify(bucket)}]`),null,'Removing the pinned stock must release the highlight');
let controls=section.children.find(c=>c.className==='panel-controls');
controls.children.find(c=>c.textContent==='Clear').onclick();
assert.equal(section.querySelector('svg').querySelectorAll('text').filter(t=>t.textContent.includes('Nifty MidSmallcap')).length,1);
assert.equal(run(`groups()[${JSON.stringify(bucket)}].some(s=>chosen.has(s))`),false);
run("state.view='relative';state.period='1M';render();");
assert.equal(run(`groups()[${JSON.stringify(bucket)}].some(s=>chosen.has(s))`),false,'Selection persists across view/period changes');
run("state.period='3M';render();");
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
for(const api of run('[...charts.values()].map(e=>e.api)'))assert.equal(api.options.width,530);
assert.ok(createdCharts.some(c=>c.removed),'Replacing a chart must dispose its TradingView instance');
assert.equal(createdCharts.filter(c=>!c.removed).length,run('charts.size'));
const selectionBefore=run('JSON.stringify([...chosen].sort())');
run("byId('grouping').onchange({target:{value:'distance'}});");
assert.equal(run('state.grouping'),'distance');
assert.equal(run('JSON.stringify([...chosen].sort())'),selectionBefore,'Regrouping must preserve symbol choices');
assert.equal(nodes.get('panels').children.length,run('Object.keys(DATA.buckets).length'));
run("byId('grouping').onchange({target:{value:'industry'}});");
assert.equal(nodes.get('panels').children.length,run('Object.keys(DATA.industry_groups).length'));
assert.equal(run('JSON.stringify([...chosen].sort())'),selectionBefore);
const observers=[];
context.IntersectionObserver=class {
  constructor(fn){this.fn=fn;this.disconnected=false;observers.push(this);}
  observe(target){this.target=target;}
  disconnect(){this.disconnected=true;}
};
run('render();');
assert.equal(run('charts.size'),0,'Offscreen charts should wait for intersection');
observers[0].fn([{isIntersecting:true}]);
assert.equal(run('charts.size'),1,'A visible panel should initialize its chart');
const oldObservers=[...observers];
run("byId('grouping').onchange({target:{value:'distance'}});");
assert.ok(oldObservers.every(o=>o.disconnected),'Regrouping must disconnect pending observers');
oldObservers.at(-1).fn([{isIntersecting:true}]);
assert.equal(run('charts.size'),0,'Queued stale observers must not recreate removed charts');
console.log(`UI checks passed: ${labelCount} endpoint labels across both groupings and 8 period/view combinations; TradingView series, gaps, lifecycle, pin reset, selection, sorting and search.`);
