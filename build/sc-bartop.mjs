export default async function (ctx) {
  const { c, evaluate: ev, sleep } = ctx;
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  await ev('(() => { const li=document.querySelector("#barracks"); const a=li&&li.querySelector("a"); if(a||li) (a||li).click(); return 1; })()');
  await sleep(2500);
  const txt = await ev("(() => { const e=[...document.querySelectorAll('div,span')].find(x=>/灵石/.test(x.textContent) && x.offsetParent && x.getBoundingClientRect().height<90); return e ? e.innerText.replace(/\\s+/g,' ').slice(0,120) : 'none'; })()");
  console.log('BAR', JSON.stringify(txt));
}