export default async function (ctx) {
  const { c, evaluate: ev, sleep } = ctx;
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  const clicked = await ev("(() => { const b=[...document.querySelectorAll('button')].find(x=>/prestige/i.test(x.id) && x.offsetParent); if(!b) return 'none'; b.click(); return b.id; })()");
  console.log('clicked', clicked);
  await sleep(1200);
  const txt = await ev("(() => { const m=document.querySelector('#modalPrestige'); return m && m.classList.contains('show') ? m.innerText : 'not shown'; })()");
  console.log('TXT', JSON.stringify(String(txt).slice(0,180)));
  const rect = await ev("(() => { const m=document.querySelector('#modalPrestige'); if(!m || !m.classList.contains('show')) return null; const r=m.querySelector('.modal-content').getBoundingClientRect(); return {x:Math.round(r.x)-6,y:Math.round(r.y)-6,width:Math.round(r.width)+12,height:Math.round(r.height)+12}; })()");
  if (rect) { const s = await c.send('Page.captureScreenshot', { format: 'png', clip: { ...rect, scale: 2 } }); (await import('node:fs')).writeFileSync('work/shots/109-prestige.png', Buffer.from(s.data,'base64')); console.log('shot'); }
}