export default async function (ctx) {
  const { c, evaluate: ev, sleep } = ctx;
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  await ev('(() => { const li=document.querySelector("#barracks"); const a=li&&li.querySelector("a"); if(a||li) (a||li).click(); return 1; })()');
  await sleep(2500);
  const t = await ev("(() => { const d=document.querySelector('[id*=barracks-area], #barracks-div'); return (d||document.body).innerText.slice(0,900); })()");
  console.log('TEXT', JSON.stringify(String(t).slice(0,900)));
}