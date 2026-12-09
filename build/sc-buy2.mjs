export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  const read = () => ev("(() => { const g=id=>{const e=document.getElementById(id);return e?e.innerText.trim():'-';}; return { dpcT:g('temp-bonus-shop-dpc-time'), coinT:g('temp-bonus-shop-coin-time'), dpcP:g('bonus-shop-dpc-percentage'), coinP:g('bonus-shop-coin-percentage'), orbsP:g('bonus-shop-orbs-percentage') }; })()");
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  await sleep(2500);
  await ev('(() => { const li=document.querySelector("#shop"); const a=li&&li.querySelector("a"); if(a||li) (a||li).click(); return 1; })()');
  await sleep(1200);
  console.log('grant', await ev('typeof window.__grantTokens'));
  await ev('(window.__grantTokens&&window.__grantTokens(),1)');
  await sleep(500);
  const t1 = await ev("(() => { const e=document.getElementById('hero-token'); return e?e.innerText:'-'; })()");
  console.log('TOKEN', JSON.stringify(t1), 'INIT', JSON.stringify(await read()));
  await ev('(() => { const b=document.getElementById("shop-button-2-1"); if(b) $(b).trigger("click"); return 1; })()');
  await sleep(900);
  const body = await ev("(() => { const m=document.getElementById('shop-body'); return m?m.innerText.replace(/\\s+/g,' ').slice(0,90):''; })()");
  console.log('MODAL', JSON.stringify(String(body)));
  await ev('(() => { const b=document.getElementById("shop-ok-button"); if(b) $(b).trigger("click"); return 1; })()');
  await sleep(1500);
  console.log('AFTER', JSON.stringify(await read()));
  console.log('TOKEN2', JSON.stringify(await ev("(() => { const e=document.getElementById('hero-token'); return e?e.innerText:'-'; })()")));
}