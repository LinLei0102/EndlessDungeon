export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  await ev('(() => { const li=document.querySelector("#shop"); const a=li&&li.querySelector("a"); if(a||li) (a||li).click(); return 1; })()');
  await sleep(1200);
  await ev('(() => { const t=document.getElementById("shop-tab-button"); if(t) t.click(); return 1; })()');
  await sleep(1500);
  const btns = await ev("[...document.querySelectorAll('#shop-area-div button')].map(b=>(b.id||'')+'|'+b.innerText.replace(/\\s+/g,' ').trim().slice(0,26))")
  console.log('N', btns.length);
  console.log('BTNS', JSON.stringify(btns.slice(0,14)).slice(0,900));
  const tok = await ev("(() => { const e=[...document.querySelectorAll('span,div')].find(x=>/^代币/.test(x.innerText||'') && x.offsetParent); return e?e.innerText.replace(/\\s+/g,' ').slice(0,30):'none'; })()");
  console.log('TOKEN', JSON.stringify(tok));
}