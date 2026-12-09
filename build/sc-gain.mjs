import { bootGame } from './boot.mjs';
export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  if (await ev("!!document.querySelector('#modalLoginForm.show')")) await bootGame(ctx);
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  await ev('(() => { const li=document.querySelector("#dungeon"); const a=li&&li.querySelector("a"); if(a||li) (a||li).click(); return 1; })()');
  await sleep(2000);
  for (let i=0;i<40;i++){ await ev('(() => { const b=document.getElementById("dpc-button"); if(b) b.click(); return 1; })()'); await sleep(150); }
  await sleep(1500);
  await ev('(() => { const li=document.querySelector("#statistic"); const a=li&&li.querySelector("a"); if(a||li) (a||li).click(); return 1; })()');
  await sleep(1500);
  const t = await ev("(() => { const e=document.getElementById('stat-current-gold-earned'); return e ? e.innerText.slice(0,200) : 'none'; })()");
  console.log('GAIN', JSON.stringify(String(t).slice(0,240)));
}