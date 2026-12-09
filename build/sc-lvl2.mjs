import { bootGame } from './boot.mjs';
export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  if (await ev("!!document.querySelector('#modalLoginForm.show')")) await bootGame(ctx);
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  const v = await ev("(() => { const g=id=>{const e=document.getElementById(id); return e ? e.textContent : 'MISSING';}; return { hero: g('hero-level'), weapon: g('weapon-level'), orbs: g('hero-orbs'), orbsPerSec: g('hero-orbs-per-sec'), sphere: g('hero-sphere') }; })()");
  console.log('VALUES', JSON.stringify(v));
  const t = await ev("(() => { const a=document.getElementById('hero-title-name'); return a ? a.parentElement.innerText.replace(/\\s+/g,' ') : 'none'; })()");
  console.log('LINE', JSON.stringify(t));
}