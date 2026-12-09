export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  await ev('(() => { const li=document.querySelector("#shop"); const a=li&&li.querySelector("a"); if(a||li) (a||li).click(); return 1; })()');
  await sleep(2500);
  const info = await ev("(() => { const d=document.getElementById('shop-area-div'); const t=document.getElementById('shop-tab-button'); return { len: d?d.innerHTML.length:-1, cls: d?d.className:'', tab: t?t.className:'', body: document.getElementById('content-area')?document.getElementById('content-area').innerText.slice(0,120):'' }; })()");
  console.log('SHOP', JSON.stringify(info).slice(0,600));
}