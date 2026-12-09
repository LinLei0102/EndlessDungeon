export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  await ev('(() => { const li=document.querySelector("#contact-dev"); const a=li&&li.querySelector("a"); (a||li).click(); return 1; })()');
  await sleep(800);
  console.log('blocked', JSON.stringify(await ev('window.__blockedExternal || []')));
  const body = await ev('document.body.innerText.slice(0,200).replace(/\\n/g," | ")');
  console.log('body', body);
}