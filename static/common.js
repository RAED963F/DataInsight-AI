
const $=id=>document.getElementById(id);
function el(tag,text,cls){const n=document.createElement(tag);if(text!==undefined)n.textContent=String(text);if(cls)n.className=cls;return n;}
function showStatus(text){$("status").textContent=text;}
let current=null;
async function request(path,opts){const r=await fetch(path,opts);const j=await r.json();if(!r.ok)throw Error(typeof j.detail==="string"?j.detail:JSON.stringify(j.detail));return j;}
function send(path,data){return request(path,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(data)});}
function display(value,renderer){current=value;$("out").replaceChildren();renderer(value,$("out"));$("export").disabled=false;}
function kpis(target,items){const wrap=el("div",undefined,"kpis");for(const [name,value] of items){const k=el("div",name,"kpi");k.append(el("strong",value??"—"));wrap.append(k);}target.append(wrap);}
function table(target,headers,rows){const wrap=el("div",undefined,"tablewrap"),t=el("table"),head=el("tr");headers.forEach(h=>head.append(el("th",h)));t.append(head);rows.forEach(row=>{const r=el("tr");row.forEach(v=>r.append(el("td",v??"—")));t.append(r);});wrap.append(t);target.append(wrap);}
function bars(target,items){const max=Math.max(0.00001,...items.map(x=>Math.abs(Number(x[1]))));for(const [label,value] of items){const row=el("div",undefined,"bar-row"),track=el("div",undefined,"track"),bar=el("div",undefined,"bar");bar.style.width=(Math.abs(Number(value))/max*100)+"%";track.append(bar);row.append(el("span",label),track,el("span",Number(value).toFixed(2)));target.append(row);}}
async function busy(fn){$("run").disabled=true;$("demo").disabled=true;showStatus("Working…");try{await fn();showStatus("Complete");}catch(e){showStatus(e.message);}finally{$("run").disabled=false;$("demo").disabled=false;}}
$("export").onclick=()=>{if(current===null)return;const url=URL.createObjectURL(new Blob([JSON.stringify(current,null,2)],{type:"application/json"})),a=el("a");a.href=url;a.download="report.json";a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);};
