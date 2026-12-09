export default async function (ctx) {
  const { c, evaluate: ev, sleep } = ctx;
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  await sleep(1500);
  await ev('(() => { const e=document.getElementById("export-import"); const a=e&&e.querySelector("a"); if(a) $(a).trigger("click"); return 1; })()');
  await sleep(900);
  const pos = await ev("(() => { const ids=['export-data-button','download-data-button','copy-data-button','paste-data-button','import-file-input','import-data-button']; return ids.map(function(id){ var el=document.getElementById(id); if(!el) return id+':N'; var r=(el.closest('label')||el).getBoundingClientRect(); return id+':'+Math.round(r.top)+','+Math.round(r.left); }); })()");
  console.log('POS', JSON.stringify(pos));
  const rect = await ev("(() => { const d=document.getElementById('export-import-area-div'); const r=d.getBoundingClientRect(); return {x:Math.round(r.x),y:Math.round(r.y),width:Math.round(r.width),height:Math.min(200,Math.round(r.height))}; })()");
  const s = await c.send('Page.captureScreenshot', { format: 'png', clip: { ...rect, scale: 1.5 } });
  (await import('node:fs')).writeFileSync('work/shots/125-exim-layout.png', Buffer.from(s.data,'base64'));
  console.log('shot');
}