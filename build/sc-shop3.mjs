export default async function (ctx) {
  const { evaluate: ev, sleep, shot } = ctx;
  const closeAll = async () => { for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); } };
  await closeAll();
  await ev('(() => { const li=document.querySelector("#shop"); const a=li && li.querySelector("a"); (a||li).click(); return 1; })()');
  await sleep(3000);
  console.log('AREA', await ev('(() => { const d=document.querySelector("#shop-area-div"); return d ? d.innerText.slice(0,500).replace(/\\n/g," | ") : "missing"; })()'));
  await shot('95-shop');
}