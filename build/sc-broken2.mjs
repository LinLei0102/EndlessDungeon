export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  await sleep(6000);
  const res = await ev("(() => { const imgs=[...document.images]; const bad=imgs.filter(i=>i.complete && i.naturalWidth===0); return { total: imgs.length, broken: bad.length, sample: [...new Set(bad.map(i=>i.getAttribute('src')))].slice(0,8) }; })()");
  console.log('CHK', JSON.stringify(res));
}