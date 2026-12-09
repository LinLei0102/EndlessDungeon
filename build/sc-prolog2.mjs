export default async function (ctx) {
  const { c, evaluate: ev, sleep } = ctx;
  await ev('localStorage.clear()');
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
  const info = await ev(`(() => {
    const q=document.querySelector('#story-queen'), k=document.querySelector('#story-king');
    const qn=document.querySelector('#queen-name'), kn=document.querySelector('#king-name');
    const body=document.querySelector('#story-body1');
    return {
      queenHidden: q ? q.className.includes('d-none') : 'no queen',
      kingHidden: k ? k.className.includes('d-none') : 'no king',
      queenName: qn ? qn.innerText : '',
      kingName: kn ? kn.innerText : '',
      bodyClass: body ? body.className : '',
      img: (document.querySelector('#queen-img')||{}).getAttribute ? document.querySelector('#queen-img').getAttribute('src') : '',
      text: (document.querySelector('#story-body1')||{}).innerText ? document.querySelector('#story-body1').innerText.slice(0,120) : ''
    };
  })()`);
  console.log('STORY', JSON.stringify(info));
  const rect = await ev('(() => { const r=document.querySelector("#first-story-div, #story-div").getBoundingClientRect(); return {x:Math.round(r.x),y:Math.round(r.y),width:Math.round(r.width),height:Math.round(r.height)}; })()');
  const res = await c.send('Page.captureScreenshot', { format: 'png', clip: { x: rect.x, y: rect.y, width: rect.width, height: rect.height, scale: 1 } });
  (await import('node:fs')).writeFileSync('work/shots/103-prolog.png', Buffer.from(res.data, 'base64'));
  console.log('shot', JSON.stringify(rect));
}