export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  const read = () => ev("(() => { const g=id=>{const e=document.getElementById(id);return e?e.innerText.trim():'-';}; return { dpcT:g('temp-bonus-shop-dpc-time'), dpsT:g('temp-bonus-shop-dps-time'), coinT:g('temp-bonus-shop-coin-time'), dpcP:g('bonus-shop-dpc-percentage'), coinP:g('bonus-shop-coin-percentage'), orbsP:g('bonus-shop-orbs-percentage') }; })()");
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  await sleep(2500);
  await ev('(() => { const li=document.querySelector("#shop"); const a=li&&li.querySelector("a"); if(a||li) (a||li).click(); return 1; })()');
  await sleep(1000);
  await ev('(() => { const t=document.getElementById("shop-tab-button"); if(t) t.click(); return 1; })()');
  await sleep(1500);
  console.log('INIT', JSON.stringify(await read()));
  for (const id of ['shop-button-2-1', 'shop-button-2-4', 'shop-button-6-4']) {
    await ev('(() => { const b=document.getElementById(' + JSON.stringify(id) + '); if(b){ b.click(); return 1;} return 0; })()');
    await sleep(700);
    const body = await ev("(() => { const m=document.getElementById('shop-body'); return m?m.innerText.replace(/\\s+/g,' ').slice(0,80):''; })()");
    await ev('(() => { const b=document.getElementById("shop-ok-button"); if(b) b.click(); return 1; })()');
    await sleep(1200);
    const st = await read();
    console.log(id, '| modal:', JSON.stringify(String(body)), '| after:', JSON.stringify(st));
  }
}