export default async function (ctx) {
  const { evaluate: ev, sleep, shot } = ctx;
  const closeAll = async () => { for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); } };
  await closeAll();
  console.log('has shop li', await ev('!!document.querySelector("#shop")'));
  await ev('(() => { const li=document.querySelector("#shop"); if(li){ const a=li.querySelector("a"); (a||li).click(); } return 1; })()');
  await sleep(4000);
  console.log('shop div', await ev('(() => { const d=document.querySelector("#shop-div"); return d ? (d.className + " :: " + d.innerText.slice(0,260).replace(/\\n/g," | ")) : "missing"; })()'));
  await shot('94-shop');
}