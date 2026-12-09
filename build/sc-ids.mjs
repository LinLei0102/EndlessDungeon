export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  await sleep(2500);
  await ev('(() => { const li=document.querySelector("#shop"); const a=li&&li.querySelector("a"); if(a||li) (a||li).click(); return 1; })()');
  await sleep(1000);
  await ev('(() => { const t=document.getElementById("shop-tab-button"); if(t) t.click(); return 1; })()');
  await sleep(1500);
  const ids = await ev("[...document.querySelectorAll('#shop-area-div button')].map(b=>b.id)")
  console.log('IDS', JSON.stringify(ids).slice(0,700));
}