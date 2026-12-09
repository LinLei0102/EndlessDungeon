export default async function (ctx) {
  const { c, evaluate: ev, sleep, shot } = ctx;
  await c.send('Page.navigate', { url: 'http://127.0.0.1:8898/__seed.html' });
  await sleep(2500);
  console.log('seed result', await ev('document.getElementById("out").textContent'));
  await c.send('Page.navigate', { url: 'http://127.0.0.1:8898/index.html' });
  await sleep(7000);
  console.log('state', JSON.stringify(await ev('({ coin: (document.querySelector("#hero-coin")||{}).innerText, stage: (document.querySelector("#stage")||{}).innerText })')));
  for (const id of ['tavern','shop','tower','gods','achievement','statistic','house','barracks','companion','gallery','warehouse','cave','pet','daily-task']) {
    await ev('(() => { const e=document.querySelector(' + JSON.stringify('#'+id+' .nav-link') + '); if(e) e.click(); return 1; })()');
    await sleep(900);
    await shot('81-' + id);
  }
}