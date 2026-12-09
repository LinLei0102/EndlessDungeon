export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  await sleep(2000);
  await ev('(() => { const e=document.getElementById("export-import"); const a=e&&e.querySelector("a"); if(a) $(a).trigger("click"); return 1; })()');
  await sleep(600);
  await ev('(() => { $(document.getElementById("export-data-button")).trigger("click"); return 1; })()');
  await sleep(600);
  await ev('window.__svA=document.getElementById("export-data").value; 1');
  console.log('A_len', await ev('window.__svA.length'));
  await ev('(() => { const e=document.getElementById("dungeon"); const a=e&&e.querySelector("a"); if(a) $(a).trigger("click"); return 1; })()');
  await sleep(800);
  for (let i=0;i<5;i++){ await ev('(() => { const b=document.getElementById("upgrade-hero-button"); if(b) $(b).trigger("click"); return 1; })()'); await sleep(300); }
  await sleep(1200);
  const lv2 = await ev("(() => (document.getElementById('hero-level')||{}).textContent)()");
  console.log('LEVEL_AFTER_UPGRADE', lv2);
  await ev('(() => { const e=document.getElementById("export-import"); const a=e&&e.querySelector("a"); if(a) $(a).trigger("click"); return 1; })()');
  await sleep(600);
  await ev('(() => { document.getElementById("import-data").value=window.__svA; $(document.getElementById("import-data-button")).trigger("click"); return 1; })()');
  await sleep(600);
  await ev('(() => { $(document.getElementById("import-data-ok-button")).trigger("click"); return 1; })()');
  await sleep(1500);
  const lv3 = await ev("(() => (document.getElementById('hero-level')||{}).textContent)()");
  const msg = await ev("(() => { const n=document.getElementById('notification-text'); return n?n.innerText.slice(0,20):''; })()");
  console.log('RESTORED_LEVEL', lv3, 'MSG', JSON.stringify(String(msg)));
}