export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  await sleep(3000);
  console.log('LINE', JSON.stringify(await ev("(() => { const a=document.getElementById('hero-title-name'); const w=document.getElementById('weapon-level'); return { line: a ? a.parentElement.innerText : 'none', weapon: w ? w.parentElement.innerText : 'none' }; })()")));
}