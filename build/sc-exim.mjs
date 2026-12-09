export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  await sleep(1500);
  const nav = await ev("(() => { const e=document.getElementById('export-import'); return e ? {cls:e.className, txt:e.innerText.trim().slice(0,20)} : 'missing'; })()");
  console.log('NAV', JSON.stringify(nav));
  await ev('(() => { const b=document.getElementById("setting"); const a=b&&b.querySelector("a"); if(a||b)(a||b).click(); return 1; })()');
  await sleep(1200);
  const entry = await ev("(() => { const b=document.getElementById('open-save-manager-button'); return b ? {txt:b.innerText.trim(), vis: !!b.offsetParent} : 'missing'; })()");
  console.log('ENTRY', JSON.stringify(entry));
  await ev('(() => { const b=document.getElementById("open-save-manager-button"); if(b) $(b).trigger("click"); return 1; })()');
  await sleep(1200);
  const page = await ev("(() => { const d=document.getElementById('export-import-div'); const btns=['export-data-button','download-data-button','copy-data-button','paste-data-button','import-data-button','import-file-input'].map(id=>{const e=document.getElementById(id); return id+':'+(e?'Y':'N');}); return { shown: d? !d.classList.contains('d-none') : false, btns }; })()");
  console.log('PAGE', JSON.stringify(page));
  await ev('(() => { const b=document.getElementById("export-data-button"); if(b) $(b).trigger("click"); return 1; })()');
  await sleep(600);
  const len = await ev("(() => { const e=document.getElementById('export-data'); return e ? e.value.length : -1; })()");
  console.log('EXPORTLEN', len);
}