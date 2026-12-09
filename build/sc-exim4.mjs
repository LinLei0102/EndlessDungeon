export default async function (ctx) {
  const { c, evaluate: ev, sleep } = ctx;
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  await sleep(1500);
  await ev('(() => { const e=document.getElementById("export-import"); const a=e&&e.querySelector("a"); if(a) $(a).trigger("click"); return 1; })()');
  await sleep(900);
  const info = await ev("(() => { const ids=['paste-data-button','import-file-input','import-data-button','export-data-button']; return ids.map(function(id){ var e=document.getElementById(id); if(!e) return id+':N'; var r=e.getBoundingClientRect(); return id+':'+Math.round(r.width)+'x'+Math.round(r.height); }); })()");
  console.log('SIZES', JSON.stringify(info));
  const s = await c.send('Page.captureScreenshot', { format: 'png' });
  (await import('node:fs')).writeFileSync('work/shots/123-exim4.png', Buffer.from(s.data,'base64'));
  console.log('shot');
}