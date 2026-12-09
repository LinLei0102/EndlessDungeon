import { bootGame } from './boot.mjs';
export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  await bootGame(ctx);
  const tut = await ev(`[...document.querySelectorAll('[id*=tutor],[id*=tutorial]')].filter(e=>e.offsetParent).map(e=>e.tagName+'#'+e.id+':'+(e.innerText||'').trim().slice(0,20))`);
  console.log('tutor els', JSON.stringify(tut).slice(0,600));
  const r = await ev(`(() => { const e=document.querySelector('#dungeon .nav-link'); if(!e) return 'no nav'; e.click(); return 'clicked'; })()`);
  console.log('nav', r);
  await sleep(1500);
  console.log('after nav', JSON.stringify(await ev(`document.body.innerText.replace(/\s+/g,' ').slice(0,300)`)));
  await ctx.shot('32-after-nav');
}