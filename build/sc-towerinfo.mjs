export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  const ok = await ev("(() => { const b=document.getElementById('tower-image-info'); if(!b) return 'no btn'; b.click(); return 'clicked'; })()");
  console.log('CLICK', ok);
  await sleep(800);
  console.log('TXT', JSON.stringify(String(await ev("(() => { const m=document.querySelector('#modalNotification'); return m && m.classList.contains('show') ? m.innerText : 'not shown'; })()")).slice(0,400)));
}