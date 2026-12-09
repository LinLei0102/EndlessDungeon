export default async function (ctx) {
  const { c, evaluate: ev, sleep } = ctx;
  const clr = await ev('localStorage.clear()');
  await c.send('Page.navigate', { url: 'http://127.0.0.1:8898/index.html' });
  await sleep(6000);
  await ev('(() => { const e=document.querySelector("#new-game"); if(e) e.click(); return 1; })()');
  await sleep(600);
  await ev('(() => { const e=document.querySelector("#gender-male-link"); if(e) e.click(); return 1; })()');
  await sleep(300);
  await ev('(() => { const e=document.querySelector("#user-name"); if(e){ e.value="测试"; e.dispatchEvent(new Event("input",{bubbles:true})); } return 1; })()');
  await sleep(300);
  await ev('(() => { const e=document.querySelector("#play-button"); if(e) e.click(); return 1; })()');
  await sleep(3500);
  for (let i = 0; i < 8; i++) {
    const st = await ev("(() => { const q=document.querySelector('#story-queen'), k=document.querySelector('#story-king'); const b=document.querySelector('#story-body1'), f=document.querySelector('#story-body-full'); const picked=(b&&!b.className.includes('d-none'))?b.innerText:((f&&!f.className.includes('d-none'))?f.innerText:''); return { q: q&&!q.className.includes('d-none'), k: k&&!k.className.includes('d-none'), txt: picked.slice(0,60), qn: (document.querySelector('#queen-name')||{}).innerText, kn: (document.querySelector('#king-name')||{}).innerText }; })()");
    console.log('step', i, JSON.stringify(st));
    const clicked = await ev('(() => { const e=document.querySelector("#next-story-button"); if(!e || e.offsetParent===null) return 0; e.click(); return 1; })()');
    if (!clicked) { console.log('no next button'); break; }
    await sleep(900);
  }
  const modals = await ev('[...document.querySelectorAll(".modal.show")].map(m=>m.id)');
  console.log('modals', JSON.stringify(modals));
}