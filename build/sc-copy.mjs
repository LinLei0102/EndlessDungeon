export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  await sleep(2000);
  console.log('NAV', await ev("(() => { const e=document.getElementById('export-import'); return e?e.className:'missing'; })()"));
  await ev('(() => { const e=document.getElementById("export-import"); const a=e&&e.querySelector("a"); if(a) $(a).trigger("click"); return 1; })()');
  await sleep(800);
  await ev('(() => { $(document.getElementById("copy-data-button")).trigger("click"); return 1; })()');
  await sleep(900);
  const t = await ev("(() => { const m=document.getElementById('modalNotification'); return m && m.classList.contains('show') ? document.getElementById('notification-text').innerText.slice(0,40) : 'no toast'; })()");
  console.log('COPY', JSON.stringify(String(t)));
}