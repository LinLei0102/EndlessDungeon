export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  await sleep(2500);
  console.log('has', await ev('typeof window.__runShop'));
  await ev('(window.__grantTokens(),1)');
  console.log('S0', await ev('window.__shopState()'));
  for (const id of [11, 21, 1]) {
    const r = await ev('window.__runShop(' + id + ')');
    await sleep(300);
    console.log(id, r, await ev('window.__shopState()'));
  }
}