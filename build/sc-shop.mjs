export default async function (ctx) {
  const { c, evaluate: ev, sleep, shot } = ctx;
  await c.send('Page.navigate', { url: 'http://127.0.0.1:8898/__seed.html' });
  await sleep(2200);
  await c.send('Page.navigate', { url: 'http://127.0.0.1:8898/index.html' });
  await sleep(8000);
  console.log('OFFLINE', await ev('(() => { const m=document.querySelector("#modalOfflineForm"); return m && m.classList.contains("show") ? m.innerText.replace(/\\n/g," | ") : "none"; })()'));
  await shot('93-offline-zh');
  for (let i=0;i<4;i++){ await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); await sleep(500); }
  await ev('(() => { const e=document.querySelector("#shop .nav-link"); if(!e) return 0; e.click(); return 1; })()');
  await sleep(1500);
  console.log('SHOP_TEXT', (await ev('document.body.innerText')).slice(0, 300).replace(/\n/g,' | '));
  await shot('93-shop-zh');
}