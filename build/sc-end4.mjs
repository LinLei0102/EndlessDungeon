export default async function (ctx) {
  const { evaluate: ev, sleep, shot } = ctx;
  const closeAll = async () => { for (let i=0;i<6;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return "done"; const b=m[m.length-1].querySelector("button"); if(!b) { document.querySelectorAll(".modal.show").forEach(x=>x.classList.remove("show")); return "forced"; } b.click(); return "clicked"; })()'); if (r==="done") break; await sleep(500); } };
  await closeAll();
  const menus = await ev('[...document.querySelectorAll("#accordionSidebar li")].map(l=>l.id)');
  for (const id of ['shop','tower','gods','achievement','statistic','house','barracks','companion','gallery','warehouse','cave','pet','artifact','daily-task','leaderboard']) {
    if (!menus.includes(id)) continue;
    await closeAll();
    await ev('(() => { const e=document.querySelector(' + JSON.stringify('#'+id+' .nav-link') + '); if(e) e.click(); return 1; })()');
    await sleep(1000);
    await closeAll();
    await shot('83-' + id);
  }
}