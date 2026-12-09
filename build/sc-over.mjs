import { MENUS } from './lib.mjs';
import { bootGame } from './boot.mjs';
export default async function (ctx) {
  const { evaluate: ev, sleep, shot } = ctx;
  if (await ev("!!document.querySelector('#modalLoginForm.show')")) await bootGame(ctx);
  const over = {};
  for (const id of MENUS) {
    await ev('(() => { const e = document.querySelector(' + JSON.stringify('#'+id+' .nav-link') + '); if (e) e.click(); return 1; })()');
    await sleep(500);
    const bad = await ev("(() => { const out=[]; document.querySelectorAll('button, .dpc-button, .rounded-card, h1,h2,h3,h4,h5,h6, label, .tab-button-active, .tab-button-unactive, .upgrade-level-button').forEach(el => { if(!el.offsetParent) return; const t=(el.innerText||'').trim(); if(!t) return; if(el.scrollWidth > el.clientWidth + 2 && el.clientWidth > 0) out.push({ id: el.id||'', cls: (el.className||'').toString().slice(0,30), t: t.slice(0,24), sw: el.scrollWidth, cw: el.clientWidth }); }); return out.slice(0,8); })()");
    if (bad.length) over[id] = bad;
  }
  console.log('OVERFLOW', JSON.stringify(over).slice(0, 3000));
  // language switch test
  await ev("(() => { const e=document.querySelector('#setting .nav-link'); if(e) e.click(); return 1; })()");
  await sleep(600);
  const sel = await ev("(() => { const r=document.querySelector('#setting-lang-en'); if(!r) return 'missing'; r.click(); return 'clicked'; })()");
  console.log('switch', sel);
  await sleep(2500);
  console.log('url', await ev('location.pathname'));
  console.log('title', await ev('document.title'));
  console.log('lang', await ev("localStorage.getItem('kid_lang')"));
  await shot('60-en-after-switch');
}