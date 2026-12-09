export default async function (ctx) {
  const { c, evaluate: ev, sleep } = ctx;
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  const candidates = await ev('[...document.querySelectorAll("[id*=labor],[id*=produce]")].map(e=>e.id).slice(0,10)');
  console.log('IDS', JSON.stringify(candidates));
  const info = await ev("(() => { const d=document.getElementById('labor-area-div'); if(!d) return 'no labor-area-div'; return { cls: d.className, txt: d.innerText.slice(0,120) }; })()");
  console.log('AREA', JSON.stringify(info));
  const rect = await ev("(() => { const d=document.getElementById('labor-area-div'); if(!d || d.className.indexOf('d-none')>=0) return null; const r=d.getBoundingClientRect(); return {x:Math.round(r.x),y:Math.round(r.y),width:Math.min(420,Math.round(r.width)),height:Math.min(300,Math.round(r.height))}; })()");
  if (rect) { const s = await c.send('Page.captureScreenshot', { format: 'png', clip: { ...rect, scale: 2 } }); (await import('node:fs')).writeFileSync('work/shots/116-labor.png', Buffer.from(s.data,'base64')); console.log('shot'); } else console.log('hidden');
}