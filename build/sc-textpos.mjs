export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  for (let i=0;i<4;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(300); }
  await ev('(() => { const e=document.getElementById("export-import"); const a=e&&e.querySelector("a"); if(a) $(a).trigger("click"); return 1; })()');
  await sleep(800);
  const info = await ev("(() => { function textRect(el){ const r=document.createRange(); r.selectNodeContents(el); const b=r.getBoundingClientRect(); return {top:Math.round(b.top),left:Math.round(b.left),w:Math.round(b.width),h:Math.round(b.height)}; } const btn=document.getElementById('paste-data-button'); const lab=document.querySelector('label.dpc-button'); return { btnBox: btn.getBoundingClientRect().toJSON(), btnText: textRect(btn), labBox: lab.getBoundingClientRect().toJSON(), labText: textRect(lab) }; })()");
  console.log('R', JSON.stringify(info).slice(0,700));
}