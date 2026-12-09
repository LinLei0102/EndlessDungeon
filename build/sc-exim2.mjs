export default async function (ctx) {
  const { c, evaluate: ev, sleep } = ctx;
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  await sleep(1500);
  await ev('(() => { const e=document.getElementById("export-import"); const a=e&&e.querySelector("a"); if(a) $(a).trigger("click"); return 1; })()');
  await sleep(900);
  const rect = await ev("(() => { const d=document.getElementById('export-import-area-div'); if(!d) return null; const r=d.getBoundingClientRect(); return {x:Math.round(r.x),y:Math.round(r.y),width:Math.min(920,Math.round(r.width)),height:Math.min(300,Math.round(r.height))}; })()");
  if (rect) { const s = await c.send('Page.captureScreenshot', { format: 'png', clip: { ...rect, scale: 2 } }); (await import('node:fs')).writeFileSync('work/shots/121-exim2.png', Buffer.from(s.data,'base64')); console.log('shot'); }
}