export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  await sleep(1800);
  await ev('(() => { const e=document.getElementById("export-import"); const a=e&&e.querySelector("a"); if(a) $(a).trigger("click"); return 1; })()');
  await sleep(600);
  await ev('(() => { $(document.getElementById("export-data-button")).trigger("click"); return 1; })()');
  await sleep(700);
  const built = await ev("(() => { var t=document.getElementById('export-data').value; var bom=String.fromCharCode(65279); var withBom=bom+t.slice(0,40)+String.fromCharCode(13,10)+t.slice(40)+String.fromCharCode(10); var dt=new DataTransfer(); dt.items.add(new File([withBom],'save.txt',{type:'text/plain'})); var inp=document.getElementById('import-file-input'); inp.files=dt.files; inp.dispatchEvent(new Event('change',{bubbles:true})); return withBom.length; })()");
  console.log('BUILT', built);
  await sleep(1000);
  await ev('(() => { $(document.getElementById("import-data-ok-button")).trigger("click"); return 1; })()');
  await sleep(1500);
  const msg = await ev("(() => { const n=document.getElementById('notification-text'); return n?n.innerText.slice(0,30):''; })()");
  const len = await ev("(() => (localStorage.getItem('hero')||'').length)()");
  console.log('BOM_IMPORT', JSON.stringify(String(msg)), 'SAVE_LEN', len);
}