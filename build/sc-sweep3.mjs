export default async function (ctx) {
  const { c, evaluate: ev, sleep } = ctx;
  await c.send('Page.navigate', { url: 'http://127.0.0.1:8898/__seed.html' });
  await sleep(2500);
  console.log('seed', await ev('document.getElementById("out").textContent'));
  await c.send('Page.navigate', { url: 'http://127.0.0.1:8898/index.html' });
  await sleep(8000);
  for (let i=0;i<6;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  const menus = await ev('[...document.querySelectorAll("#accordionSidebar li")].map(l=>l.id)');
  const seen = {};
  for (const id of menus) {
    if (id === 'clear-game' || id === 'contact-dev') continue;
    await ev('(() => { const li=document.querySelector(' + JSON.stringify('#'+id) + '); const a=li&&li.querySelector("a"); if(a||li) (a||li).click(); return 1; })()');
    await sleep(700);
    const lines = await ev('document.body.innerText.split("\\n")');
    for (const l of lines) { const t=l.trim(); if(!t) continue; if(!/[A-Za-z]{2,}/.test(t)) continue; if(!/[A-Za-z]{2,}\\s+[A-Za-z]{2,}/.test(t) && !/[\u4e00-\u9fff]/.test(t)) continue; seen[t]=(seen[t]||0)+1; }
  }
  const arr = Object.entries(seen).sort((a,b)=>b[1]-a[1]);
  console.log('SUSPECT', arr.length);
  for (const [k,v] of arr.slice(0,40)) console.log(v, '|', k.slice(0,110));
}