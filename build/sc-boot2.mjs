import { bootGame } from './boot.mjs';
export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  await bootGame(ctx);
  console.log('discord text:', JSON.stringify(await ev(`document.querySelector('#discordLink') ? document.querySelector('#discordLink').textContent : 'none'`)));
  const ids = await ev(`[...document.querySelectorAll('button')].filter(b=>b.offsetParent).map(b=>(b.id||'')+':'+b.innerText.trim()).slice(0,20)`);
  console.log('buttons', JSON.stringify(ids));
  for (let i=0;i<6;i++){
    const r = await ev(`(() => { const b=[...document.querySelectorAll('button')].filter(x=>x.offsetParent && /skip|finish|close/i.test(x.id)); if(!b.length) return 'none'; b[0].click(); return b[0].id; })()`);
    console.log('tutor skip', r);
    if (r==='none') break;
    await sleep(1200);
  }
  await sleep(1500);
  console.log('state', JSON.stringify(await ev(`({ side: !document.querySelector('#accordionSidebar').className.includes('d-none'), txt: document.body.innerText.replace(/\s+/g,' ').slice(0,200) })`)));
  await ctx.shot('31-zh-main2');
}