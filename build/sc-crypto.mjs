export default async function (ctx) {
  const { c, evaluate: ev, sleep } = ctx;
  await sleep(2000);
  const info = await ev("(() => ({ cjs: typeof CryptoJS, aes: (typeof CryptoJS!=='undefined' && CryptoJS.AES) ? 'yes' : 'no', scripts: [...document.querySelectorAll('script[src]')].map(s=>s.getAttribute('src')).filter(Boolean) }))()");
  console.log('INFO', JSON.stringify(info).slice(0,700));
  const bad = c.events.filter(e=>e.method==='Network.responseReceived' && e.params && e.params.response && e.params.response.status>=400).map(e=>e.params.response.url);
  console.log('FAILED', JSON.stringify([...new Set(bad)].slice(0,5)));
}