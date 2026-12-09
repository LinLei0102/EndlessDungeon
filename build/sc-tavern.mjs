export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  await sleep(2000);
  await ev('(() => { const e=document.getElementById("tavern"); const a=e&&e.querySelector("a"); if(a) $(a).trigger("click"); return 1; })()');
  await sleep(1500);
  const ppl = await ev("(() => { const d=document.getElementById('tavern-area-div'); return d?d.innerText.replace(/\\s+/g,' ').slice(0,120):'none'; })()");
  console.log('TAVERN', JSON.stringify(String(ppl)));
  const hasEn = await ev("/Bartender/.test(document.body.innerText)");
  console.log('HAS_BARTENDER', hasEn);
}