export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  await sleep(1000);
  const has = await ev('typeof window.__kidSave');
  console.log('HOOK', has);
  await ev('(() => { if(window.__kidSave) window.__kidSave(); return 1; })()');
  await sleep(1500);
  console.log('SAVE_LEN', await ev("(() => (localStorage.getItem('hero')||'').length)()"));
  await ev('(() => { const e=document.getElementById("export-import"); const a=e&&e.querySelector("a"); if(a) $(a).trigger("click"); return 1; })()');
  await sleep(600);
  await ev('(() => { $(document.getElementById("export-data-button")).trigger("click"); return 1; })()');
  await sleep(700);
  console.log('EXPORT_LEN', await ev("document.getElementById('export-data').value.length"));
}