export default async function (ctx) {
  const { c, evaluate: ev, sleep } = ctx;
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  await sleep(1500);
  await ev('(() => { const e=document.getElementById("export-import"); const a=e&&e.querySelector("a"); if(a) $(a).trigger("click"); return 1; })()');
  await sleep(900);
  const s = await c.send('Page.captureScreenshot', { format: 'png' });
  (await import('node:fs')).writeFileSync('work/shots/124-exim-final.png', Buffer.from(s.data,'base64'));
  const ok = await ev("(() => ['export-data-button','download-data-button','copy-data-button','paste-data-button','import-file-input','import-data-button'].every(id=>!!document.getElementById(id))")
  console.log('ALL_PRESENT', ok);
}