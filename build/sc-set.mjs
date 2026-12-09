export default async function (ctx) {
  const { evaluate: ev, sleep, shot } = ctx;
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  await ev('(() => { const li=document.querySelector("#setting"); const a=li&&li.querySelector("a"); (a||li).click(); return 1; })()');
  await sleep(1500);
  const t = await ev('(() => { const d=document.querySelector("#global-setting-div"); return d ? d.innerText.replace(/\\n/g," | ") : "missing"; })()');
  console.log('SETTING', String(t).slice(0, 700));
  console.log('ORBS', await ev('(() => { const e=document.querySelector("#hero-orbs-per-sec"); return e ? e.innerText : "none"; })()'));
  await shot('98-setting');
}