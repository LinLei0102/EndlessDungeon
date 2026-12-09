export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  await sleep(2500);
  await ev('(() => { const e=document.getElementById("companion"); const a=e&&e.querySelector("a"); if(a) $(a).trigger("click"); return 1; })()');
  await sleep(1500);
  const txt = await ev("(() => { const d=document.getElementById('companion-area-div')||document.body; return d.innerText.replace(/\\s+/g,' ').slice(0,200); })()");
  const err = await ev('window.__lastErr||"none"');
  console.log('COMP', JSON.stringify(String(txt).slice(0,220)), 'ERR', err);
}