export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  await sleep(2000);
  const t = await ev("(() => { const e=document.getElementById('zh-build-tag'); return e ? { text: e.innerText, vis: !!e.offsetParent } : 'missing'; })()");
  const foot = await ev("(() => { const e=document.getElementById('copyright'); return e?e.innerText.replace(/\\s+/g,' ').slice(0,40):''; })()");
  console.log('TAG', JSON.stringify(t), 'FOOT', JSON.stringify(String(foot)));
}