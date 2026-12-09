export default async function (ctx) {
  const { c, evaluate: ev, sleep } = ctx;
  await c.send('Page.navigate', { url: 'http://127.0.0.1:8898/index.html' });
  await sleep(5000);
  await ev('(() => { const e=document.querySelector("#new-game"); if(e) e.click(); return 1; })()');
  await sleep(700);
  await ev('(() => { const e=document.querySelector("#gender-male-link"); if(e) e.click(); return 1; })()');
  await sleep(300);
  await ev('(() => { const e=document.querySelector("#user-name"); if(e){ e.value="测评"; e.dispatchEvent(new Event("input",{bubbles:true})); } return 1; })()');
  await sleep(300);
  await ev('(() => { const e=document.querySelector("#play-button"); if(e) e.click(); return 1; })()');
  await sleep(2500);
  await ev('(() => { const e=document.querySelector("#skip-story-button"); if(e) e.click(); return 1; })()');
  await sleep(800);
  await ev('(() => { const e=document.querySelector("#skip-story-ok-button"); if(e) e.click(); return 1; })()');
  await sleep(2000);
  console.log('ready', (await ev('document.body.innerText')).slice(0,80).replace(/\n/g,' | '));
}