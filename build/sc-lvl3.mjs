import { bootGame } from './boot.mjs';
export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  if (await ev("!!document.querySelector('#modalLoginForm.show')")) await bootGame(ctx);
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  console.log('before', JSON.stringify(await ev("({ hero: (document.getElementById('hero-level')||{}).textContent, coin: (document.getElementById('hero-coin')||{}).textContent })")));
  for (let i=0;i<3;i++){ await ev("(() => { const b=document.getElementById('upgrade-hero-button'); if(b) b.click(); return 1; })()"); await sleep(500); }
  console.log('after', JSON.stringify(await ev("({ hero: (document.getElementById('hero-level')||{}).textContent, coin: (document.getElementById('hero-coin')||{}).textContent, dmg: (document.getElementById('hero-dpc')||{}).textContent })")));
}