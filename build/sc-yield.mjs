export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  const y = await ev("(() => { const el=[...document.querySelectorAll('div,span')].find(e=>/Yield/.test(e.textContent) && e.children.length<3); return el ? el.outerHTML.slice(0,300) : 'none'; })()");
  console.log('YIELD', y);
  const p = await ev("(() => { const m=document.querySelector('#modalPrestige'); return m ? m.innerText : 'no modal'; })()");
  console.log('PRESTIGE', JSON.stringify(String(p).slice(0,200)));
}