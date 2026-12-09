export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  for (let i=0;i<4;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(300); }
  await ev('(() => { const e=document.getElementById("export-import"); const a=e&&e.querySelector("a"); if(a) $(a).trigger("click"); return 1; })()');
  await sleep(800);
  const info = await ev("(() => { const b=document.getElementById('paste-data-button'); const l=document.querySelector('label.dpc-button'); const cs=el=>{const s=getComputedStyle(el); return {h:Math.round(el.getBoundingClientRect().height), pad:s.padding, lh:s.lineHeight, fs:s.fontSize, m:s.margin};}; return { btn: cs(b), label: cs(l) }; })()");
  console.log('CS', JSON.stringify(info));
}