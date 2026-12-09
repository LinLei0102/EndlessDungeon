export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  await sleep(2000);
  await ev('(() => { const e=document.getElementById("artifact"); const a=e&&e.querySelector("a"); if(a) $(a).trigger("click"); return 1; })()');
  await sleep(1200);
  const tabs = await ev("[...document.querySelectorAll('[id*=artifact][id*=tab]')].map(t=>t.id)")
  console.log('TABS', JSON.stringify(tabs).slice(0,400));
  for (const id of tabs) { await ev('(() => { const t=document.getElementById(' + JSON.stringify(id) + '); if(t) $(t).trigger("click"); return 1; })()'); await sleep(600); }
  const hasOwned = await ev("/owned/i.test(document.body.innerText)");
  const hasZh = await ev("document.body.innerText.includes('已拥有')");
  console.log('OWNED_EN', hasOwned, 'ZH', hasZh);
}