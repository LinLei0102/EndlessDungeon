export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  await sleep(1500);
  await ev("(() => { var i=document.createElement('img'); i.id='__t'; i.src='assets/images/mullein.svg'; document.body.appendChild(i); return 1; })()");
  await sleep(1200);
  const r = await ev("(() => { var i=document.getElementById('__t'); return i ? { src: i.getAttribute('src'), w: i.naturalWidth } : 'gone'; })()");
  console.log('FALLBACK', JSON.stringify(r));
}