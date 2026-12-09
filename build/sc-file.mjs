export default async function (ctx) {
  const { c, evaluate: ev, sleep } = ctx;
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  await sleep(1500);
  await ev('(() => { const e=document.getElementById("export-import"); const a=e&&e.querySelector("a"); if(a) $(a).trigger("click"); return 1; })()');
  await sleep(700);
  await ev('(() => { const b=document.getElementById("export-data-button"); if(b) $(b).trigger("click"); return 1; })()');
  await sleep(600);
  await ev("(() => { const txt=document.getElementById('export-data').value; const dt=new DataTransfer(); dt.items.add(new File([txt], 'save.txt', {type:'text/plain'})); const inp=document.getElementById('import-file-input'); inp.files=dt.files; inp.dispatchEvent(new Event('change',{bubbles:true})); return 1; })()");
  await sleep(1200);
  const res = await ev("(() => ({ len: (document.getElementById('import-data').value||'').length, modal: (document.getElementById('modalImportDataForm')||{className:''}).className }))()");
  console.log('FILE', JSON.stringify(res));
  const rect = await ev("(() => { const d=document.getElementById('export-import-area-div'); if(!d) return null; const r=d.getBoundingClientRect(); return {x:Math.round(r.x),y:Math.round(r.y),width:Math.min(900,Math.round(r.width)),height:Math.min(320,Math.round(r.height))}; })()");
  if (rect) { const s = await c.send('Page.captureScreenshot', { format: 'png', clip: { ...rect, scale: 2 } }); (await import('node:fs')).writeFileSync('work/shots/120-exim.png', Buffer.from(s.data,'base64')); console.log('shot'); }
}