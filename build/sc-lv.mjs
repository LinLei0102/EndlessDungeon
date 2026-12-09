export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  const info = await ev("(() => { const els=[...document.querySelectorAll('div,span')].filter(e=>e.children.length===0 && /Lv/.test(e.textContent)); return els.slice(0,6).map(e=>({ id: e.id||'', cls: String(e.className).slice(0,24), txt: e.textContent, html: e.outerHTML.slice(0,180) })); })()");
  console.log('LV', JSON.stringify(info).slice(0, 1500));
  const box = await ev("(() => { const els=[...document.querySelectorAll('div,span')].filter(e=>e.children.length===0 && /\u25a1|\ufffd/.test(e.textContent)); return els.slice(0,5).map(e=>e.outerHTML.slice(0,160)); })()");
  console.log('BOX', JSON.stringify(box).slice(0, 800));
}