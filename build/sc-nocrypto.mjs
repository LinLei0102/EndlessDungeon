export default async function (ctx) {
  const { c, evaluate: ev, sleep } = ctx;
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  await sleep(2200);
  await ev('(() => { const e=document.getElementById("export-import"); const a=e&&e.querySelector("a"); if(a) $(a).trigger("click"); return 1; })()');
  await sleep(600);
  await ev('(() => { $(document.getElementById("export-data-button")).trigger("click"); return 1; })()');
  await sleep(700);
  console.log('NORMAL_LEN', await ev("document.getElementById('export-data').value.length"));
  await ev('(() => { try { window.CryptoJS=undefined; } catch(e){} document.getElementById("export-data").value=""; $(document.getElementById("export-data-button")).trigger("click"); return 1; })()');
  await sleep(900);
  const msg = await ev("(() => { const n=document.getElementById('notification-text'); return n?n.innerText.slice(0,40):'none'; })()");
  console.log('NO_CRYPTO_MSG', JSON.stringify(String(msg)));
  const errs = await ev("(() => window.__errCount||0)()");
  console.log('ERRS', errs);
}