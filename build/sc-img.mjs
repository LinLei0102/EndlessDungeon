import { bootGame } from './boot.mjs';
export default async function (ctx) {
  const { evaluate: ev, sleep, shot } = ctx;
  if (await ev("!!document.querySelector('#modalLoginForm.show')")) await bootGame(ctx);
  await ev("(() => { const e=document.querySelector('#dungeon .nav-link'); if(e) e.click(); return 1; })()");
  await sleep(1200);
  const info = await ev("(() => { const im=document.querySelector('#hero-dpc-icon'); return im ? { src: im.getAttribute('src'), complete: im.complete, nw: im.naturalWidth, cls: im.className, title: im.title, alt: im.alt } : 'none'; })()");
  console.log('icon', JSON.stringify(info));
  const all = await ev("(() => { const bad=[...document.images].filter(i=>!i.complete||i.naturalWidth===0); return { total: document.images.length, bad: bad.length, sample: bad.slice(0,5).map(i=>i.getAttribute('src')) }; })()");
  console.log('images', JSON.stringify(all));
  await shot('50-diag');
}