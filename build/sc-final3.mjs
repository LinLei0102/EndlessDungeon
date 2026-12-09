export default async function (ctx) {
  const { c, evaluate: ev, sleep } = ctx;
  await c.send('Network.setBlockedURLs', { urls: [] });
  await c.send('Page.navigate', { url: 'http://127.0.0.1:8898/index.html' });
  await sleep(6000);
  const st = await ev("(() => ({ cjs: typeof CryptoJS, flag: !!window.__zhNoCrypto, modal: (document.getElementById('notification-text')||{}).innerText.slice(0,30), level: (document.getElementById('hero-level')||{}).textContent }))()");
  console.log('START', JSON.stringify(st));
  for (let i=0;i<10;i++){ await ev('(() => { const b=document.getElementById("dpc-button"); if(b) $(b).trigger("click"); return 1; })()'); await sleep(150); }
  await sleep(2500);
  const save = await ev("(() => (localStorage.getItem('hero')||'').length)()");
  console.log('SAVE_LEN', save);
  await ev('(() => { const e=document.getElementById("export-import"); const a=e&&e.querySelector("a"); if(a) $(a).trigger("click"); return 1; })()');
  await sleep(600);
  await ev('(() => { $(document.getElementById("export-data-button")).trigger("click"); return 1; })()');
  await sleep(700);
  console.log('EXPORT_LEN', await ev("document.getElementById('export-data').value.length"));
}