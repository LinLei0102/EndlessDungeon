export default async function (ctx) {
  const { c, evaluate: ev, sleep } = ctx;
  for (let i = 0; i < 6; i++) {
    const st = await ev("(() => { const q=document.querySelector('#story-queen'), k=document.querySelector('#story-king'); const b=document.querySelector('#story-body1'), f=document.querySelector('#story-body-full'); const picked=(b&&!b.className.includes('d-none'))?b.innerText:((f&&!f.className.includes('d-none'))?f.innerText:''); return { q: q&&!q.className.includes('d-none'), k: k&&!k.className.includes('d-none'), txt: picked.slice(0,70), qn: (document.querySelector('#queen-name')||{}).innerText, kn: (document.querySelector('#king-name')||{}).innerText }; })()");
    console.log('step', i, JSON.stringify(st));
    await ev('(() => { const e=document.querySelector("#next-story-button"); if(e) e.click(); return 1; })()');
    await sleep(900);
  }
  const tail = await ev('document.body.innerText');
  console.log('after', String(tail).slice(0, 200));
}