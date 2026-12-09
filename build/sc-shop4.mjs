export default async function (ctx) {
  const { c, evaluate: ev, sleep } = ctx;
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  await ev('(() => { const li=document.querySelector("#shop"); const a=li&&li.querySelector("a"); if(a||li) (a||li).click(); return 1; })()');
  await sleep(2500);
  const t = await ev("(() => { const d=document.querySelector('#shop-area-div'); return d ? d.innerText.slice(0,300) : 'none'; })()");
  console.log('SHOP', JSON.stringify(String(t).slice(0,400)));
  const rect = await ev("(() => { const d=document.querySelector('#shop-area-div'); if(!d) return null; const r=d.getBoundingClientRect(); return {x:Math.round(r.x),y:Math.round(r.y),width:Math.min(900,Math.round(r.width)),height:Math.min(300,Math.round(r.height))}; })()");
  if (rect && rect.height > 30) { const s = await c.send('Page.captureScreenshot', { format: 'png', clip: { ...rect, scale: 2 } }); (await import('node:fs')).writeFileSync('work/shots/117-shop.png', Buffer.from(s.data,'base64')); console.log('shot'); } else console.log('no rect');
}