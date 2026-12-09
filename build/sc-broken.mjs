export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  await sleep(6000);
  const bad = await ev("(() => { const out=[...document.images].filter(i=>i.complete && i.naturalWidth===0).map(i=>i.getAttribute('src')); return [...new Set(out)].slice(0,12); })()");
  console.log('BROKEN', JSON.stringify(bad));
  const pending = await ev('[..document.images] && 0');
}