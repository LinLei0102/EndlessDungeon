export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  await ev('(() => { const li=document.querySelector("#shop"); const a=li&&li.querySelector("a"); if(a||li) (a||li).click(); return 1; })()');
  await sleep(1000);
  await ev('(() => { const t=document.getElementById("shop-tab-button"); if(t) t.click(); return 1; })()');
  await sleep(1200);
  const before = await ev("(() => ({ coinTimer: (document.getElementById('temp-bonus-shop-coin-time')||{}).innerText, coinPct: (document.getElementById('bonus-shop-coin-percentage')||{}).innerText, token: (document.getElementById('hero-token')||{}).innerText }))()");
  console.log('BEFORE', JSON.stringify(before));
  await ev('(() => { const b=document.getElementById("shop-button-2-1"); if(b) b.click(); return 1; })()');
  await sleep(900);
  const modal = await ev("(() => { const m=document.getElementById('shop-body'); return m ? m.innerText.slice(0,120) : 'no modal'; })()");
  console.log('MODAL', JSON.stringify(String(modal)));
  await ev('(() => { const b=document.getElementById("shop-ok-button"); if(b) b.click(); return 1; })()');
  await sleep(1500);
  const after = await ev("(() => ({ coinTimer: (document.getElementById('temp-bonus-shop-coin-time')||{}).innerText, coinPct: (document.getElementById('bonus-shop-coin-percentage')||{}).innerText, token: (document.getElementById('hero-token')||{}).innerText }))()");
  console.log('AFTER', JSON.stringify(after));
}