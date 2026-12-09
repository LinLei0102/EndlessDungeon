export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  const menu = await ev('[...document.querySelectorAll("#accordionSidebar li")].map(l=>l.id)');
  console.log('MENU', JSON.stringify(menu).slice(0,300));
  await ev('(() => { const li=document.querySelector("#tower"); const a=li&&li.querySelector("a"); if(a||li) (a||li).click(); return 1; })()');
  await sleep(1500);
  const btn = await ev("(() => { const b=document.querySelector('[id^=tower-battle-button], #battle-tower-button, [id*=tower][id*=start]'); return b ? b.id : 'none'; })()");
  console.log('BTN', btn);
  await sleep(6000);
  const log = await ev("(() => { const e=document.getElementById('dungeon-battle-log-area-div'); return e ? e.innerText.slice(0,240) : 'none'; })()");
  console.log('LOG', JSON.stringify(String(log).slice(0,300)));
}