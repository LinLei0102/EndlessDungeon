export default async function (ctx) {
  const { c, evaluate: ev, sleep, shot } = ctx;
  await c.send('Page.navigate', { url: 'http://127.0.0.1:8898/__seed.html' });
  await sleep(2500);
  console.log('seed', await ev('document.getElementById("out").textContent'));
  await c.send('Page.navigate', { url: 'http://127.0.0.1:8898/index.html' });
  await sleep(9000);
  const open = await ev('[...document.querySelectorAll(".modal.show")].map(m=>m.id)');
  console.log('modals', JSON.stringify(open));
  const txt = await ev('(() => { const m=document.querySelector("#modalOfflineForm"); return m ? m.innerText : "no offline modal"; })()');
  console.log('OFFLINE_TEXT', JSON.stringify(txt));
  await shot('91-offline-zh');
}