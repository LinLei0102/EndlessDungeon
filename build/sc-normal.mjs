export default async function (ctx) {
  const { c, evaluate: ev, sleep } = ctx;
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  await sleep(4000);
  const info = await ev("(() => ({ cjs: typeof CryptoJS, flag: !!window.__zhNoCrypto, level: (document.getElementById('hero-level')||{}).textContent, modal: (document.getElementById('notification-text')||{}).innerText.slice(0,20) }))()");
  console.log('NORMAL', JSON.stringify(info));
  await ev('(() => { const e=document.getElementById("export-import"); const a=e&&e.querySelector("a"); if(a) $(a).trigger("click"); return 1; })()');
  await sleep(600);
  await ev('(() => { $(document.getElementById("export-data-button")).trigger("click"); return 1; })()');
  await sleep(700);
  console.log('EXPORT_LEN', await ev("document.getElementById('export-data').value.length"));
}