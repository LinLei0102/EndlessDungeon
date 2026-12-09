export default async function (ctx) {
  const { c, evaluate: ev, sleep } = ctx;
  await ev('localStorage.clear()');
  await c.send('Page.navigate', { url: 'http://127.0.0.1:8898/index.html' });
  await sleep(6000);
  await ev('(() => { const e=document.querySelector("#new-game"); if(e) e.click(); return 1; })()');
  await sleep(600);
  await ev('(() => { const e=document.querySelector("#gender-male-link"); if(e) e.click(); return 1; })()');
  await sleep(300);
  await ev('(() => { const e=document.querySelector("#user-name"); if(e){ e.value="阿雷"; e.dispatchEvent(new Event("input",{bubbles:true})); } return 1; })()');
  await sleep(300);
  await ev('(() => { const e=document.querySelector("#play-button"); if(e) e.click(); return 1; })()');
  await sleep(3000);
  await ev('(() => { const e=document.querySelector("#skip-story-button"); if(e) e.click(); return 1; })()');
  await sleep(700);
  await ev('(() => { const e=document.querySelector("#skip-story-ok-button"); if(e) e.click(); return 1; })()');
  await sleep(3000);
  const v = await ev("(() => ({ hero: (document.getElementById('hero-level')||{}).textContent, title: (document.getElementById('hero-title-name')||{}).textContent, name: (document.getElementById('hero-user-name')||{}).textContent, line: (document.getElementById('hero-title-name')||{parentElement:{}}).parentElement.innerText }))()");
  console.log('NEW', JSON.stringify(v));
}