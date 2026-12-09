export default async function (ctx) {
  const { c, evaluate: ev, sleep, shot } = ctx;
  const closeAll = async () => { for (let i=0;i<4;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return "done"; const b=m[m.length-1].querySelector("button"); if(!b) return "none"; b.click(); return "c"; })()'); if (r!=="c") break; await sleep(400); } };
  await c.send('Page.navigate', { url: 'http://127.0.0.1:8898/__seed.html' });
  await sleep(2200);
  await c.send('Page.navigate', { url: 'http://127.0.0.1:8898/index.html' });
  await sleep(8000);
  console.log('MODAL', await ev('(() => { const m=document.querySelector("#modalOfflineForm"); return m && m.classList.contains("show") ? m.innerText.replace(/\\n/g," | ") : "none"; })()'));
  await shot('91-offline-zh');
  await closeAll();
  for (const id of ['tower','bank','tavern','achievement','statistic','shop','gods','barracks','companion','warehouse','cave','pet','gallery','daily-task','leaderboard','artifact','house','dungeon']) {
    const has = await ev('!!document.querySelector(' + JSON.stringify('#'+id+' .nav-link') + ')');
    if (!has) continue;
    await closeAll();
    await ev('(() => { const e=document.querySelector(' + JSON.stringify('#'+id+' .nav-link') + '); e.click(); return 1; })()');
    await sleep(900);
    await closeAll();
    await sleep(300);
    await shot('92-' + id);
  }
}