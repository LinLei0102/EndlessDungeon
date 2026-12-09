export default async function (ctx) {
  const { c, evaluate: ev, sleep } = ctx;
  for (let i=0;i<4;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(300); }
  await ev('(() => { const e=document.getElementById("export-import"); const a=e&&e.querySelector("a"); if(a) $(a).trigger("click"); return 1; })()');
  await sleep(800);
  const rect = await ev("(() => { const b=document.getElementById('paste-data-button'); const r=b.getBoundingClientRect(); return {x:Math.round(r.x)-4,y:Math.round(r.y)-6,width:330,height:48}; })()");
  const s = await c.send('Page.captureScreenshot', { format: 'png', clip: { ...rect, scale: 3 } });
  (await import('node:fs')).writeFileSync('work/shots/126-btns-zoom.png', Buffer.from(s.data,'base64'));
  console.log('shot');
}