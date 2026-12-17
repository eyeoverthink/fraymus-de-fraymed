'use strict';
const $ = id => document.getElementById(id);
let current = null, busy = false, auth = sessionStorage.getItem('fraymusToken') || '';
async function api(path, opts={}) {
  const headers = {'Content-Type':'application/json',...opts.headers};
  if(auth) headers.Authorization='Bearer '+auth;
  const resp = await fetch(path,{...opts,headers});
  const out=await resp.json();
  if(!resp.ok) throw new Error(out.error||`HTTP ${resp.status}`);
  return out;
}
function node(tag, content, className='') {const el=document.createElement(tag);el.textContent=content;if(className)el.className=className;return el;}
function renderStages() {
  for(let pass=1;pass<=2;pass++){
    const root=$('pass'+pass);root.replaceChildren();
    for(let i=1;i<=8;i++){
      const n=(pass-1)*8+i;
      const entry=current?.stages?.find(s=>s.number===n);
      const b=node('button', '', 'stage '+(entry?.status==='complete'?'done':entry?.status==='failed'?'failed':''));
      b.append(node('b',String(n)),node('small',entry?.name||`Provider ${i}`));
      b.onclick=()=>inspect(n);
      root.append(b);
    }
  }
}
function inspect(n){
  const entry=current?.stages?.find(s=>s.number===n);
  document.querySelectorAll('.stage').forEach(x=>x.classList.remove('selected'));
  const all=document.querySelectorAll('.stage');if(all[n-1])all[n-1].classList.add('selected');
  $('inspectorTag').textContent=`Stage ${n}`;
  $('inspector').textContent=entry?JSON.stringify(entry,null,2):'Stage not yet executed.';
}
function renderLedger(){
  const root=$('ledger');root.replaceChildren();
  if(!current) {root.append(node('p','No ledger yet.','muted'));return;}
  for(const [key,records] of Object.entries(current.ledger||{})){
    if(!records.length)continue;
    root.append(node('h3',`${key.replaceAll('_',' ')} (${records.length})`));
    const ul=document.createElement('ul');
    for(const record of records){const li=document.createElement('li');li.append(document.createTextNode(record.text+' '),node('em',`[stage ${record.stage} · unverified]`));ul.append(li)}
    root.append(ul);
  }
}
function render(){
  $('status').textContent=current?.status||'Ready';
  $('stagecount').textContent=`${current?.stages?.length||0} / 16`;
  $('entrycount').textContent=Object.values(current?.ledger||{}).reduce((sum,v)=>sum+v.length,0);
  $('export').disabled=!current?.stages?.length;
  renderStages();renderLedger();
  if(current?.stages?.length)inspect(current.stages.length);
}
async function history(){try{
  const list=await api('/api/runs');const root=$('history');root.replaceChildren();
  if(!list.length)root.append(node('p','No runs saved yet.','muted'));
  for(const run of list){const b=node('button',`${new Date(run.created_at).toLocaleString()} • ${run.status} • ${run.stages}/16 • ${run.request}`);b.onclick=async()=>{try{current=await api('/api/runs/'+run.id);$('request').value=current.request;render()}catch(e){alert(e.message)}};root.append(b)}
}catch(e){if(e.message==='Unauthorized'){const value=prompt('Local server token (if configured):');if(value!==null){auth=value;sessionStorage.setItem('fraymusToken',auth);return history()}}console.error(e)}}
$('run').onclick=async()=>{if(busy)return;const request=$('request').value.trim();if(!request)return alert('Enter a request.');busy=true;$('run').disabled=true;$('run').textContent='Executing chain…';$('status').textContent='Running';try{current=await api('/api/run',{method:'POST',body:JSON.stringify({request,approve_remote:$('remote').checked})});render();await history()}catch(e){$('status').textContent='Error';alert(e.message)}finally{busy=false;$('run').disabled=false;$('run').textContent='Run double-pass chain →'}};
$('export').onclick=async()=>{if(!current)return;try{const data=await api('/api/export/'+current.id,{method:'POST',body:'{}'});const blob=new Blob([JSON.stringify(data,null,2)],{type:'application/json'});const url=URL.createObjectURL(blob);const a=document.createElement('a');a.href=url;a.download=data.id+'.json';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000)}catch(e){alert(e.message)}};
$('refresh').onclick=history;
(async()=>{try{const cfg=await api('/api/config');const demo=cfg.slots.every(s=>s.kind==='demo');$('mode').textContent=demo?'DEMO':'CONFIGURED';$('modetype').textContent=demo?'Synthetic':'Provider adapters'}catch(e){console.error(e)}await history();render()})();
