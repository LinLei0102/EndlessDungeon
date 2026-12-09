export default async function (ctx) {
  const { c, evaluate: ev, sleep } = ctx;
  await c.send('Network.setBlockedURLs', { urls: ['*crypto-js*'] });
  await c.send('Page.navigate', { url: 'http://127.0.0.1:8898/index.html' });
  await sleep(7000);
  const info = await ev("(() => ({ cjs: typeof CryptoJS, flag: !!window.__zhNoCrypto, notice: (document.getElementById('notification-text')||{}).innerText }))()");
  console.log('BLOCKED', JSON.stringify(info).slice(0,400));
}