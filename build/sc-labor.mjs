export default async function (ctx) {
  const { c, evaluate: ev, sleep } = ctx;
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  const found = await ev("(() => { const els=[...document.querySelectorAll('div')].filter(e=>/产出/.test(e.textContent) && e.offsetParent && e.getBoundingClientRect().height>30 && e.getBoundingClientRect().height<220); return els.length ? els[0].id+'|'+els[0].className : 'none'; })()");
  console.log('found', found);
  const rect = await ev("(() => { const els=[...document.querySelectorAll('div')].filter(e=>/产出/.test(e.textContent) && e.offsetParent && e.getBoundingClientRect().height>30 && e.getBoundingClientRect().height<220); if(!els.length) return null; const r=els[0].getBoundingClientRect(); return {x:Math.round(r.x),y:Math.round(r.y),width:Math.min(760,Math.round(r.width)),height:Math.round(r.height)}; })()");
  if (rect) { const s = await c.send('Page.captureScreenshot', { format: 'png', clip: { ...rect, scale: 2 } }); (await import('node:fs')).writeFileSync('work/shots/110-labor.png', Buffer.from(s.data,'base64')); console.log('shot', JSON.stringify(rect)); }
}