import { bootGame } from './boot.mjs';
export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  await ev('localStorage.clear()');
  await ctx.c.send('Page.navigate', { url: 'http://127.0.0.1:8898/index.html' });
  await sleep(6000);
  await bootGame(ctx);
  for (let i=0;i<6;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  await sleep(2500);
  await ev('(() => { if(window.__kidSave) window.__kidSave(); return 1; })()');
  await sleep(1500);
  const res = await ev("(() => ({ save: (localStorage.getItem('hero')||'').length, level: (document.getElementById('hero-level')||{}).textContent, flag: !!window.__zhNoCrypto }))()");
  console.log('AFTER_BOOT', JSON.stringify(res));
  await ev('(() => { const e=document.getElementById("export-import"); const a=e&&e.querySelector("a"); if(a) $(a).trigger("click"); return 1; })()');
  await sleep(600);
  await ev('(() => { $(document.getElementById("export-data-button")).trigger("click"); return 1; })()');
  await sleep(800);
  console.log('EXPORT_LEN', await ev("document.getElementById('export-data').value.length"));
}