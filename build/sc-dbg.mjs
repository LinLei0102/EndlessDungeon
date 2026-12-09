export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  const d = await ev("(() => { const D=window.__dbg; if(!D) return 'no dbg'; return { level: D.uh(), nf: String(D.nf(D.uh())), txt: D.txt() }; })()");
  console.log('DBG', JSON.stringify(d));
  await ev('(() => { window.__dbg && window.__dbg.call(); return 1; })()');
  await sleep(400);
  console.log('AFTER', JSON.stringify(await ev("(() => ({ level: window.__dbg.uh(), txt: window.__dbg.txt(), el: (document.getElementById('hero-level')||{}).textContent }))()")));
}