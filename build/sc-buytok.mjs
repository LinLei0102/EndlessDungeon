export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  await ev('(() => { const li=document.querySelector("#shop"); const a=li&&li.querySelector("a"); if(a||li) (a||li).click(); return 1; })()');
  await sleep(1000);
  await ev('(() => { const t=document.getElementById("shop-tab-button"); if(t) t.click(); return 1; })()');
  await sleep(1200);
  const t = await ev("(() => { const els=[...document.querySelectorAll('div,span')].filter(x=>/代币/.test(x.textContent) && x.children.length<=2 && x.offsetParent); return els.slice(0,3).map(x=>x.innerText.replace(/\\s+/g,' ').slice(0,40)); })()");
  console.log('TOKEN_EL', JSON.stringify(t));
  await ev('(() => { const b=document.getElementById("shop-button-2-1"); if(b) b.click(); return 1; })()');
  await sleep(900);
  const n = await ev("(() => { const m=[...document.querySelectorAll('.modal.show')]; return m.map(x=>x.innerText.replace(/\\s+/g,' ').slice(0,80)); })()");
  console.log('MODALS', JSON.stringify(n).slice(0,600));
}