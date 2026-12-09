export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  await ev('(() => { const li=document.querySelector("#shop"); const a=li&&li.querySelector("a"); if(a||li) (a||li).click(); return 1; })()');
  await sleep(2000);
  const btns = await ev("[...document.querySelectorAll('#shop-area-div button')].slice(0,40).map(b=>b.id+'|'+b.innerText.replace(/\\s+/g,' ').trim().slice(0,30))")
  console.log('BTNS', JSON.stringify(btns).slice(0,900));
  const tok = await ev("(() => { const e=[...document.querySelectorAll('div,span')].find(x=>/代币/.test(x.textContent) && x.children.length<=1); return e ? e.innerText.replace(/\\s+/g,' ').slice(0,40) : 'none'; })()");
  console.log('TOKEN', JSON.stringify(tok));
}