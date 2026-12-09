export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  const closeAll = async () => { for (let i=0;i<4;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return "done"; const b=m[m.length-1].querySelector("button"); if(!b) return "none"; b.click(); return "c"; })()'); if (r!=="c") break; await sleep(400); } };
  await closeAll();
  const menus = await ev('[...document.querySelectorAll("#accordionSidebar li")].map(l=>l.id)');
  const bad = {};
  for (const id of menus) {
    await closeAll();
    await ev('(() => { const e=document.querySelector(' + JSON.stringify('#'+id+' .nav-link') + '); if(e) e.click(); return 1; })()');
    await sleep(700);
    const list = await ev('[...document.images].filter(i=>i.offsetParent && (!i.complete || i.naturalWidth===0)).map(i=>i.getAttribute("src"))');
    for (const s of list) bad[s] = (bad[s] || 0) + 1;
  }
  console.log('BROKEN_IMAGES', JSON.stringify(bad).slice(0, 2000));
}