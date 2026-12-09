export default async function (ctx) {
  const { c, evaluate: ev, sleep } = ctx;
  await ev("(() => { window.__errs=[]; window.addEventListener('error', e=>window.__errs.push(String(e.message).slice(0,120))); window.addEventListener('unhandledrejection', e=>window.__errs.push('REJ:'+String(e.reason).slice(0,120))); const oe=console.error; console.error=(...a)=>{window.__errs.push('E:'+a.map(String).join(' ').slice(0,120)); oe(...a)}; return 1; })()");
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  const menus = await ev('[...document.querySelectorAll("#accordionSidebar li")].map(l=>l.id)');
  for (const id of menus) {
    if (['clear-game','contact-dev'].includes(id)) continue;
    await ev('(() => { const li=document.querySelector(' + JSON.stringify('#'+id) + '); const a=li&&li.querySelector("a"); if(a||li) (a||li).click(); return 1; })()');
    await sleep(500);
  }
  console.log('ERRORS', JSON.stringify(await ev('window.__errs || []')));
}