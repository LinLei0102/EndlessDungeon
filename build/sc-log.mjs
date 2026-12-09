import { bootGame } from './boot.mjs';
export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  if (await ev("!!document.querySelector('#modalLoginForm.show')")) await bootGame(ctx);
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  const li = await ev('(() => { const e=document.querySelector("#dungeon .nav-link"); if(e) e.click(); return 1; })()');
  await sleep(4000);
  const t = await ev("(() => { const ids=['battle-log','dungeon-battle-log','log-area','battle-log-area']; for (const id of ids){ const e=document.getElementById(id); if(e) return id+': '+e.innerText.slice(0,200); } const e=[...document.querySelectorAll('[id*=log]')].find(x=>x.offsetParent); return e ? e.id+': '+e.innerText.slice(0,200) : 'none'; })()");
  console.log('LOG', JSON.stringify(String(t).slice(0,300)));
}