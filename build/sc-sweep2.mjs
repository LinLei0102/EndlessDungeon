import { MENUS } from './lib.mjs';
export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  const closeAll = async () => { for (let i=0;i<4;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return "done"; const b=m[m.length-1].querySelector("button"); if(!b) return "none"; b.click(); return "c"; })()'); if (r!=="c") break; await sleep(400); } };
  await closeAll();
  const seen = {};
  for (const id of MENUS) {
    await closeAll();
    await ev('(() => { const e=document.querySelector(' + JSON.stringify('#'+id+' .nav-link') + '); if(e) e.click(); return 1; })()');
    await sleep(700);
    const lines = await ev('document.body.innerText.split("\\n")');
    for (const l of lines) {
      const t = l.trim();
      if (!t) continue;
      if (!/[A-Za-z]{2,}/.test(t)) continue;
      if (!/[A-Za-z]{2,}\s+[A-Za-z]{2,}/.test(t) && !/[\u4e00-\u9fff]/.test(t)) continue;
      seen[t] = (seen[t] || 0) + 1;
    }
  }
  const arr = Object.entries(seen).sort((a,b)=>b[1]-a[1]);
  console.log('SUSPECT', arr.length);
  for (const [k,v] of arr.slice(0,70)) console.log(v, '|', k.slice(0,120));
}