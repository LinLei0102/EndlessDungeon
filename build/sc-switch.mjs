import { bootGame } from './boot.mjs';
export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  if (await ev("!!document.querySelector('#modalLoginForm.show')")) await bootGame(ctx);
  await sleep(2500);
  const before = await ev("(() => { const s=document.querySelector('#hero-coin'); return s ? s.innerText : 'none'; })()");
  console.log('coin before', before);
  console.log('saved?', await ev("typeof window.__kidSave"));
  await ev("window.__kidSave && window.__kidSave()");
  await sleep(800);
  const size = await ev("localStorage.getItem('hero') ? localStorage.getItem('hero').length : 0");
  console.log('save len', size);
  await ev("(() => { document.querySelector('#setting .nav-link').click(); return 1; })()");
  await sleep(500);
  await ev("(() => { document.querySelector('#setting-lang-en').click(); return 1; })()");
  await sleep(3000);
  console.log('after switch url', await ev('location.pathname'));
  const st = await ev("(() => { const s=document.querySelector('#hero-coin'); return s ? s.innerText : 'none'; })()");
  console.log('coin after', st);
  await ev("(() => { const l=document.querySelector('#setting-lang-zh'); if(l) l.click(); return 1; })()");
  await sleep(3000);
  console.log('back url', await ev('location.pathname'));
  console.log('coin back', await ev("(() => { const s=document.querySelector('#hero-coin'); return s ? s.innerText : 'none'; })()"));
}