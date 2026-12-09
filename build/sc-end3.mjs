export default async function (ctx) {
  const { c, evaluate: ev, sleep, shot } = ctx;
  await c.send('Page.navigate', { url: 'http://127.0.0.1:8898/__seed.html' });
  await sleep(2500);
  console.log('seed', await ev('document.getElementById("out").textContent'));
  await c.send('Page.navigate', { url: 'http://127.0.0.1:8898/index.html' });
  await sleep(9000);
  const menus = await ev('[...document.querySelectorAll("#accordionSidebar li")].map(l=>l.id)');
  console.log('menus', JSON.stringify(menus));
  for (const id of ['tavern','shop','tower','gods','achievement','statistic','house','barracks','companion','gallery','warehouse','cave','pet','artifact','tutorial']) {
    if (!menus.includes(id)) continue;
    await ev('(() => { const e=document.querySelector(' + JSON.stringify('#'+id+' .nav-link') + '); if(e) e.click(); return 1; })()');
    await sleep(1100);
    await shot('82-' + id);
  }
}