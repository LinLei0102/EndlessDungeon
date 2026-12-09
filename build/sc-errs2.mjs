export default async function (ctx) {
  const { c, evaluate: ev, sleep } = ctx;
  await ev("(() => { window.__errs=[]; var NL=String.fromCharCode(10); window.addEventListener('error', function(e){ window.__errs.push(String(e.message).slice(0,90) + ' @ ' + String((e.error&&e.error.stack)||'').split(NL).slice(1,3).join(' | ')); }); return 1; })()");
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  for (const id of ['gods','cave','barracks','house','companion','pet','gallery','tower','tavern','shop']) {
    await ev('(() => { const li=document.querySelector(' + JSON.stringify('#'+id) + '); const a=li&&li.querySelector("a"); if(a||li) (a||li).click(); return 1; })()');
    await sleep(600);
    const errs = await ev('JSON.stringify(window.__errs)');
    if (errs !== '[]') { console.log(id, errs.slice(0, 600)); await ev('window.__errs=[]'); }
  }
}