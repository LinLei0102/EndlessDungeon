export default async function (ctx) {
  const { c, evaluate: ev, sleep } = ctx;
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  const menus = await ev('[...document.querySelectorAll("#accordionSidebar li")].map(l=>l.id)');
  for (const id of menus) {
    if (['clear-game','contact-dev'].includes(id)) continue;
    await ev('(() => { const li=document.querySelector(' + JSON.stringify('#'+id) + '); const a=li&&li.querySelector("a"); if(a||li) (a||li).click(); return 1; })()');
    await sleep(500);
  }
  const bad = c.events.filter(e=>e.method==='Network.responseReceived' && e.params && e.params.response && e.params.response.status >= 400)
    .map(e=>{ try { return decodeURIComponent(e.params.response.url); } catch(err){ return e.params.response.url; } });
  const uniq = [...new Set(bad)];
  console.log('FAILED', uniq.length);
  uniq.slice(0,20).forEach(u=>console.log('  ', u.replace('http://127.0.0.1:8898/','')));
}