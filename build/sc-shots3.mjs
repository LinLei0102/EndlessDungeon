import { bootGame } from './boot.mjs';
export default async function (ctx) {
  const { c, evaluate: ev, sleep } = ctx;
  if (await ev("!!document.querySelector('#modalLoginForm.show')")) await bootGame(ctx);
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  const r1 = await ev("(() => { const e=document.querySelector('.enemy-area'); if(!e) return null; const r=e.getBoundingClientRect(); return {x:Math.round(r.x)-6,y:Math.round(r.y)-6,width:Math.round(r.width)+12,height:Math.round(r.height)+12}; })()");
  if (r1) { const s1 = await c.send('Page.captureScreenshot', { format: 'png', clip: { ...r1, scale: 2 } }); (await import('node:fs')).writeFileSync('work/shots/107-enemy.png', Buffer.from(s1.data,'base64')); console.log('enemy shot'); }
  await ev('(() => { const li=document.querySelector("#setting"); const a=li&&li.querySelector("a"); if(a||li) (a||li).click(); return 1; })()');
  await sleep(800);
  await ev('(() => { const t=document.querySelector("#automation-setting-tab-link"); if(t) t.click(); return 1; })()');
  await sleep(900);
  const r2 = await ev("(() => { const e=document.querySelector('#automation-setting-div'); if(!e) return null; const r=e.getBoundingClientRect(); return {x:Math.round(r.x),y:Math.round(r.y),width:Math.min(700, Math.round(r.width)),height:Math.min(420, Math.round(r.height))}; })()");
  if (r2) { const s2 = await c.send('Page.captureScreenshot', { format: 'png', clip: { ...r2, scale: 2 } }); (await import('node:fs')).writeFileSync('work/shots/108-automation.png', Buffer.from(s2.data,'base64')); console.log('auto shot'); }
}