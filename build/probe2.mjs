import { boot, evaluate, shot, sleep } from './cdp.mjs';
const c = await boot('http://127.0.0.1:8899/index.html');
await sleep(5000);
const el = await evaluate(c, `(() => {
  const out = [];
  document.querySelectorAll('[id]').forEach(e => { const cs=getComputedStyle(e); if (cs.display!=='none') out.push({id:e.id, tag:e.tagName, cls:e.className.toString().slice(0,40), vis: cs.visibility, txt:(e.innerText||'').slice(0,40)}); });
  return out.slice(0,120);
})()`);
console.log(JSON.stringify(el, null, 1).slice(0,4000));
c.close();