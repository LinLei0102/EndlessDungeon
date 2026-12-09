export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  const res = await ev("(() => { const out={}; ['hero-level','weapon-level','hero-user-name'].forEach(id=>{ const e=document.getElementById(id); if(!e){ out[id]='missing'; return; } const t=e.textContent; out[id]={ text: t, codes: Array.from(t).map(c=>c.codePointAt(0).toString(16)), font: getComputedStyle(e).fontFamily, parentText: e.parentElement ? e.parentElement.innerText.slice(0,40) : '' }; }); return out; })()");
  console.log('RES', JSON.stringify(res).slice(0, 1200));
}