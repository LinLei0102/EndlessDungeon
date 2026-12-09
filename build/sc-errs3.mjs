export default async function (ctx) {
  const { c, evaluate: ev, sleep } = ctx;
  await c.send('Page.navigate', { url: 'http://127.0.0.1:8898/__seed.html' });
  await sleep(2200);
  await c.send('Page.navigate', { url: 'http://127.0.0.1:8898/index.html' });
  await sleep(8000);
  await ev("(() => { window.__errs=[]; window.addEventListener('error', function(e){ window.__errs.push(String(e.message).slice(0,90)); }); return 1; })()");
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  for (const id of ['cave','pet','gods','barracks','house','companion','gallery','tower','tavern','shop','warehouse','artifact']) {
    await ev('(() => { const li=document.querySelector(' + JSON.stringify('#'+id) + '); const a=li&&li.querySelector("a"); if(a||li) (a||li).click(); return 1; })()');
    await sleep(500);
  }
  console.log('ERRORS', await ev('JSON.stringify(window.__errs)'));
}