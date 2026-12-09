export default async function (ctx) {
  const { c, evaluate: ev, sleep } = ctx;
  await c.send('Page.navigate', { url: 'http://127.0.0.1:8898/__seed.html' });
  await sleep(2200);
  await c.send('Page.navigate', { url: 'http://127.0.0.1:8898/index.html' });
  await sleep(8000);
  for (let i=0;i<6;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  const menus = await ev('[...document.querySelectorAll("#accordionSidebar li")].map(l=>l.id)');
  for (const id of menus) {
    if (['clear-game','contact-dev','privacy-policy','credits','support'].includes(id)) continue;
    await ev('(() => { const li=document.querySelector(' + JSON.stringify('#'+id) + '); const a=li&&li.querySelector("a"); if(a||li) (a||li).click(); return 1; })()');
    await sleep(600);
    const t = await ev('document.body.innerText');
    const zh = String(t).slice(0, 60).replace(/\s+/g, ' ');
    console.log(id.padEnd(14), String(t).length, '|', zh);
  }
}