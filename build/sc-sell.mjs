export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  await ev('(() => { const li=document.querySelector("#warehouse"); const a=li&&li.querySelector("a"); (a||li).click(); return 1; })()');
  await sleep(2000);
  console.log('SELLBTN', await ev('(() => { const els=[...document.querySelectorAll("button")].filter(b=>b.offsetParent && /Sell/i.test(b.innerText)); return els.map(e=>e.id+" | "+e.innerText+" | "+e.outerHTML.slice(0,160)); })()'));
  console.log('GEARLABEL', await ev('(() => { const e=document.querySelector("#total-partner-sphere"); return e ? e.parentElement.innerText : "none"; })()'));
}