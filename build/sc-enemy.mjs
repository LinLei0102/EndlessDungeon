import { bootGame } from './boot.mjs';
export default async function (ctx) {
  const { c, evaluate: ev, sleep } = ctx;
  if (await ev("!!document.querySelector('#modalLoginForm.show')")) await bootGame(ctx);
  for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); }
  const enemy = await ev("(() => { const e=document.querySelector('.enemy-name'); return e ? e.innerText.trim() : 'missing'; })()");
  console.log('ENEMY', JSON.stringify(enemy));
  await ev('(() => { const li=document.querySelector("#setting"); const a=li&&li.querySelector("a"); if(a||li) (a||li).click(); return 1; })()');
  await sleep(900);
  await ev('(() => { const t=document.querySelector("#automation-setting-tab-link"); if(t) t.click(); return 1; })()');
  await sleep(900);
  const labels = await ev("[...document.querySelectorAll('#automation-setting-div label')].map(l=>l.innerText.trim()).filter(t=>t)");
  console.log('AUTOMATION_LABELS', JSON.stringify(labels).slice(0, 400));
}