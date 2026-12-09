export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  await sleep(2500);
  const lv = await ev("(() => (document.getElementById('hero-level')||{}).textContent)()");
  const nav = await ev("(() => { const e=document.getElementById('export-import'); return e?e.className:'missing'; })()");
  const err = await ev('window.__lastError||"none"');
  console.log('SMOKE', JSON.stringify({ level: lv, nav: nav, err: err }));
}