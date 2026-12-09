import { bootGame } from './boot.mjs';
export default async function (ctx) {
  const { c, evaluate: ev, sleep } = ctx;
  if (await ev("!!document.querySelector('#modalLoginForm.show')")) await bootGame(ctx);
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  const txt = await ev("(() => { const a=document.getElementById('hero-title-name'); const w=document.getElementById('weapon-level'); const b=document.getElementById('upgrade-weapon-text'); return { hero: a ? a.parentElement.innerText.trim() : 'none', weapon: w ? w.parentElement.innerText.trim() : 'none', upgrade: b ? b.innerText.trim() : 'none' }; })()");
  console.log('TXT', JSON.stringify(txt));
  const rect = await ev("(() => { const a=document.getElementById('hero-title-name'); if(!a) return null; const box=a.closest('div').parentElement; const r=box.getBoundingClientRect(); return {x:Math.round(r.x)-4,y:Math.round(r.y)-4,width:Math.min(520,Math.round(r.width)+8),height:Math.round(r.height)+8}; })()");
  if (rect) { const s = await c.send('Page.captureScreenshot', { format: 'png', clip: { ...rect, scale: 2 } }); (await import('node:fs')).writeFileSync('work/shots/112-level.png', Buffer.from(s.data,'base64')); console.log('shot'); }
}