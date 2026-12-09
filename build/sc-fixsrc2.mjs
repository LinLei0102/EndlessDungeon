export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  for (let i=0;i<4;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(300); }
  const res = await ev("(() => { const el=document.createElement('img'); el.setAttribute('src','assets/images/战斗中.svg'); return el.getAttribute('src'); })()");
  console.log('SETATTR', res);
}