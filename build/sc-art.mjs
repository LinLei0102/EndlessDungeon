export default async function (ctx) {
  const { c, evaluate: ev, sleep } = ctx;
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  await ev('(() => { const li=document.querySelector("#artifact"); const a=li&&li.querySelector("a"); if(a||li) (a||li).click(); return 1; })()');
  await sleep(1500);
  const t = await ev("(() => { const e=document.querySelector('[id^=artifact-desc-]'); return e ? e.innerText : 'none'; })()");
  console.log('DESC', JSON.stringify(t));
  const rect = await ev("(() => { const e=document.querySelector('[id^=artifact-desc-]'); if(!e) return null; const box=e.closest('.rounded-card')||e.parentElement.parentElement; const r=box.getBoundingClientRect(); return {x:Math.round(r.x),y:Math.round(r.y),width:Math.min(700,Math.round(r.width)),height:Math.min(180,Math.round(r.height))}; })()");
  if (rect) { const s = await c.send('Page.captureScreenshot', { format: 'png', clip: { ...rect, scale: 2 } }); (await import('node:fs')).writeFileSync('work/shots/111-artifact.png', Buffer.from(s.data,'base64')); console.log('shot'); }
}