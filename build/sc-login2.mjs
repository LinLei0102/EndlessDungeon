export default async function (ctx) {
  const { c, evaluate: ev, sleep, shot } = ctx;
  await ev('localStorage.clear()');
  await c.send('Page.navigate', { url: 'http://127.0.0.1:8898/index.html' });
  await sleep(6000);
  await ev('(() => { const e=document.querySelector("#new-game"); if(e) e.click(); return 1; })()');
  await sleep(1200);
  await ev('(() => { const e=document.querySelector("#cloud-save-switch"); if(e && !e.checked){ e.click(); } return 1; })()');
  await sleep(800);
  await shot('100-login-form-zh');
}