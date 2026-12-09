export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  await sleep(2500);
  console.log('TESTTOKEN', await ev('String(window.__TESTTOKEN)'));
  const tok = await ev("(() => { const e=[...document.querySelectorAll('[id*=token]')].map(x=>x.id+':'+x.innerText); return e.slice(0,6); })()");
  console.log('TOKELS', JSON.stringify(tok));
  await ev('(() => { const li=document.querySelector("#shop"); const a=li&&li.querySelector("a"); if(a||li) (a||li).click(); return 1; })()');
  await sleep(1000);
  await ev('(() => { const t=document.getElementById("shop-tab-button"); if(t) t.click(); return 1; })()');
  await sleep(1500);
  const info = await ev("(() => { const b=document.getElementById('shop-button-2-1'); return b ? { text: b.innerText.replace(/\\s+/g,' ').trim(), disabled: b.disabled, cls: b.className, rect: JSON.stringify(b.getBoundingClientRect()) } : 'no btn'; })()");
  console.log('BTN', JSON.stringify(info).slice(0,400));
  await ev('(() => { const b=document.getElementById("shop-button-2-1"); if(b) b.dispatchEvent(new MouseEvent("click",{bubbles:true})); return 1; })()');
  await sleep(900);
  const n = await ev("(() => { const m=[...document.querySelectorAll('.modal')].map(x=>x.id+':'+x.className); return m.slice(0,8); })()");
  console.log('MODALS', JSON.stringify(n).slice(0,500));
}