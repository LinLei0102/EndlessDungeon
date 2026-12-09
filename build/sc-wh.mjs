export default async function (ctx) {
  const { c, evaluate: ev, sleep } = ctx;
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  await ev('(() => { const li=document.querySelector("#warehouse"); const a=li&&li.querySelector("a"); if(a||li) (a||li).click(); return 1; })()');
  await sleep(2000);
  const t = await ev("(() => { const els=[...document.querySelectorAll('[id$=\"-empty-div\"]')]; return els.length ? els.map(e=>e.innerText).join(' | ').slice(0,200) : 'none'; })()");
  console.log('EMPTY', JSON.stringify(String(t).slice(0,220)));
  const rect = await ev("(() => { const e=document.querySelector('[id$=\"-empty-div\"]'); if(!e) return null; const r=e.getBoundingClientRect(); return {x:Math.round(r.x)-6,y:Math.round(r.y)-6,width:Math.min(520,Math.round(r.width)+12),height:Math.round(r.height)+12}; })()");
  if (rect) { const s = await c.send('Page.captureScreenshot', { format: 'png', clip: { ...rect, scale: 2 } }); (await import('node:fs')).writeFileSync('work/shots/119-wh.png', Buffer.from(s.data,'base64')); console.log('shot'); } else console.log('no rect');
}