import { bootGame } from './boot.mjs';
export default async function (ctx) {
  const { c, evaluate: ev, sleep } = ctx;
  if (await ev("!!document.querySelector('#modalLoginForm.show')")) await bootGame(ctx);
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  await ev('(() => { const li=document.querySelector("#hero")||document.querySelector("#dungeon"); const a=li&&li.querySelector("a"); if(a||li) (a||li).click(); return 1; })()');
  await sleep(1200);
  const rect = await ev("(() => { const e=document.querySelector('#sticky-topbar')||document.querySelector('.hero-area'); if(!e) return null; const r=e.getBoundingClientRect(); return {x:Math.round(r.x),y:Math.round(r.y),width:Math.min(900,Math.round(r.width)),height:Math.min(200,Math.round(r.height))}; })()");
  if (rect && rect.width > 50) { const s = await c.send('Page.captureScreenshot', { format: 'png', clip: { ...rect, scale: 2 } }); (await import('node:fs')).writeFileSync('work/shots/113-topbar.png', Buffer.from(s.data,'base64')); console.log('shot', JSON.stringify(rect)); } else console.log('no rect');
}