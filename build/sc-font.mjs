export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  for (let i=0;i<4;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(300); }
  await ev('(() => { const e=document.getElementById("export-import"); const a=e&&e.querySelector("a"); if(a) $(a).trigger("click"); return 1; })()');
  await sleep(800);
  const info = await ev("(() => { const b=document.getElementById('paste-data-button'); const l=document.querySelector('label.dpc-button'); const f=el=>{const s=getComputedStyle(el); return {ff:s.fontFamily, fs:s.fontSize, fw:s.fontWeight, ls:s.letterSpacing};}; return {btn:f(b), label:f(l), body:f(document.body)}; })()");
  console.log('FONT', JSON.stringify(info));
}