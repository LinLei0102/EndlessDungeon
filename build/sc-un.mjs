export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  const before = await ev("(() => ({ name: (document.getElementById('hero-user-name')||{}).textContent, level: (document.getElementById('hero-level')||{}).textContent }))()");
  console.log('BEFORE', JSON.stringify(before));
  await ev('(() => { if(window.__dbg) window.__dbg.un(); return 1; })()');
  await sleep(500);
  console.log('AFTER', JSON.stringify(await ev("(() => ({ name: (document.getElementById('hero-user-name')||{}).textContent, level: (document.getElementById('hero-level')||{}).textContent }))()")));
  console.log('USERNAME', await ev('window.__dbg ? String(window.__dbg.nf(window.__dbg.uh())) : "n/a"'));
}