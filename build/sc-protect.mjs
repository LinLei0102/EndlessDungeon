export default async function (ctx) {
  const { c, evaluate: ev, sleep } = ctx;
  await c.send('Network.setBlockedURLs', { urls: ['*crypto-js*'] });
  await ev('localStorage.setItem("hero", "SENTINEL_VALUE")').catch(()=>{});
  await c.send('Page.navigate', { url: 'http://127.0.0.1:8898/index.html' });
  await sleep(7000);
  const v = await ev("(() => ({ flag: !!window.__zhNoCrypto, save: (localStorage.getItem('hero')||'').slice(0,20) }))()");
  console.log('PROTECT', JSON.stringify(v));
}