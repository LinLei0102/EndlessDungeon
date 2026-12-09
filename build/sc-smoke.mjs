import { bootGame } from './boot.mjs';
export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  if (await ev("!!document.querySelector('#modalLoginForm.show')")) await bootGame(ctx);
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  await sleep(2500);
  const v = await ev("(() => { const g=id=>{const e=document.getElementById(id);return e?e.textContent:'-';}; const imgs=[...document.images]; return { coin:g('hero-coin'), dps:g('hero-dps'), level:g('hero-level'), imgs:imgs.length, broken:imgs.filter(i=>i.naturalWidth===0).length }; })()");
  console.log('SMOKE', JSON.stringify(v));
}