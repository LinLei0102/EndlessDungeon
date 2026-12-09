export default async function (ctx) {
  const { c, evaluate: ev, sleep } = ctx;
  for (let i=0;i<4;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(300); }
  const res = await ev("(() => { const out={}; const d=$('<div>'); d.append('<img src=\"assets/images/远程.svg\">'); out.append = d.find('img').attr('src'); const d2=$('<div>'); d2.html('<img src=\"assets/images/自动点击器-ticket.svg\">'); out.html = d2.find('img').attr('src'); const img=$('<img>'); img.attr('src','assets/images/近战.svg'); out.attr = img.attr('src'); const el=document.createElement('img'); el.setAttribute('src','assets/images/战斗中.svg'); out.setAttr = el.getAttribute('src'); return out; })()");
  console.log('RES', JSON.stringify(res));
}