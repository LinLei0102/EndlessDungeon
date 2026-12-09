export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  await sleep(2000);
  const before = await ev("(() => { const h=localStorage.getItem('hero')||''; return { len: h.length, level: (document.getElementById('hero-level')||{}).textContent }; })()");
  console.log('BEFORE', JSON.stringify(before));
  await ev('(() => { const e=document.getElementById("export-import"); const a=e&&e.querySelector("a"); if(a) $(a).trigger("click"); return 1; })()');
  await sleep(700);
  await ev('(() => { $(document.getElementById("export-data-button")).trigger("click"); return 1; })()');
  await sleep(700);
  await ev('(() => { var t=document.getElementById("export-data").value; document.getElementById("import-data").value=t; $(document.getElementById("import-data-button")).trigger("click"); return 1; })()');
  await sleep(700);
  await ev('(() => { $(document.getElementById("import-data-ok-button")).trigger("click"); return 1; })()');
  await sleep(1500);
  const okMsg = await ev("(() => { const n=document.getElementById('notification-text'); return n?n.innerText.slice(0,30):'none'; })()");
  const after = await ev("(() => { const h=localStorage.getItem('hero')||''; return { len: h.length }; })()");
  console.log('OK_MSG', JSON.stringify(String(okMsg)), 'AFTER', JSON.stringify(after));
  await ev('(() => { const b=document.querySelector("#notification-ok-button"); if(b) $(b).trigger("click"); return 1; })()');
  await sleep(600);
  await ev('(() => { document.getElementById("import-data").value="TOTALLY_BAD_DATA"; $(document.getElementById("import-data-button")).trigger("click"); return 1; })()');
  await sleep(600);
  await ev('(() => { $(document.getElementById("import-data-ok-button")).trigger("click"); return 1; })()');
  await sleep(1200);
  const badMsg = await ev("(() => { const n=document.getElementById('notification-text'); return n?n.innerText.slice(0,40):'none'; })()");
  const kept = await ev("(() => (localStorage.getItem('hero')||'').length)()");
  console.log('BAD_MSG', JSON.stringify(String(badMsg)), 'KEPT', kept);
}