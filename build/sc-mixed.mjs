import { MENUS } from './lib.mjs';
import { bootGame } from './boot.mjs';
export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  if (await ev("!!document.querySelector('#modalLoginForm.show')")) await bootGame(ctx);
  const seen = {};
  for (const id of MENUS) {
    await ev('(() => { const e = document.querySelector(' + JSON.stringify('#'+id+' .nav-link') + '); if (e) e.click(); return 1; })()');
    await sleep(600);
    const lines = await ev("document.body.innerText.split('\\n')");
    for (const l of lines) {
      const t = l.trim();
      if (!t) continue;
      const cjk = /[\u4e00-\u9fff]/.test(t);
      const lat = /[A-Za-z]{2,}/.test(t);
      if (cjk && lat) seen[t] = (seen[t] || 0) + 1;
    }
  }
  const arr = Object.entries(seen).sort((a,b)=>b[1]-a[1]);
  console.log('MIXED', arr.length);
  for (const [k,v] of arr.slice(0,120)) console.log(v, '|', k.slice(0,120));
}