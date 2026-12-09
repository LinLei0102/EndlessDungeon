export default async function (ctx) {
  const { c, evaluate: ev, sleep } = ctx;
  await c.send('Network.setBlockedURLs', { urls: ['*crypto-js*'] });
  await c.send('Page.navigate', { url: 'http://127.0.0.1:8898/index.html' });
  await sleep(6000);
  const info = await ev("(() => ({ cjs: typeof CryptoJS, noCryptoFlag: !!window.__zhNoCrypto, level: (document.getElementById('hero-level')||{}).textContent, title: (document.getElementById('hero-title-name')||{}).textContent }))()");
  console.log('BLOCKED', JSON.stringify(info));
  const fails = c.events.filter(e=>e.method==='Network.responseReceived' && e.params && e.params.response && e.params.response.status>=400).map(e=>e.params.response.url);
  console.log('FAILED_URLS', JSON.stringify([...new Set(fails)].slice(0,4)));
}