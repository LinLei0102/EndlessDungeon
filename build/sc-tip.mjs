export default async function (ctx) {
  const { c, evaluate: ev, sleep } = ctx;
  await ev('localStorage.clear()');
  await c.send('Page.navigate', { url: 'http://127.0.0.1:8898/index.html' });
  await sleep(6000);
  await ev('(() => { const e=document.querySelector("#new-game"); if(e) e.click(); return 1; })()');
  await sleep(600);
  await ev('(() => { const e=document.querySelector("#gender-male-link"); if(e) e.click(); return 1; })()');
  await sleep(300);
  await ev('(() => { const e=document.querySelector("#user-name"); if(e){ e.value="测试"; e.dispatchEvent(new Event("input",{bubbles:true})); } return 1; })()');
  await sleep(300);
  await ev('(() => { const e=document.querySelector("#play-button"); if(e) e.click(); return 1; })()');
  await sleep(3000);
  await ev('(() => { const e=document.querySelector("#skip-story-button"); if(e) e.click(); return 1; })()');
  await sleep(700);
  await ev('(() => { const e=document.querySelector("#skip-story-ok-button"); if(e) e.click(); return 1; })()');
  await sleep(2500);
  for (let i=0;i<6;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const bs=[...m[m.length-1].querySelectorAll("button")]; const pick=bs.find(b=>/save-kingdom|ok|yes|play|close/i.test(b.id))||bs[0]; if(pick) pick.click(); return 1; })()'); if(!r) break; await sleep(900); }
  console.log('text', (await ev('document.body.innerText')).slice(0,200).replace(/\n/g, ' | '));
  const tip = await ev("(() => { const els=[...document.querySelectorAll('div')].filter(d=>d.className && String(d.className).indexOf('tour')>=0); return els.map(e=>e.className+' :: '+e.innerText.slice(0,160)); })()");
  console.log('TOUR', JSON.stringify(tip).slice(0, 800));
  const rect = await ev("(() => { const els=[...document.querySelectorAll('div')].filter(d=>d.className && String(d.className).indexOf('tour')>=0 && d.innerText.trim().length>10); if(!els.length) return null; const r=els[0].getBoundingClientRect(); return {x:Math.max(0,Math.round(r.x)-10),y:Math.max(0,Math.round(r.y)-10),width:Math.round(r.width)+20,height:Math.round(r.height)+20}; })()");
  if (rect) { const res = await c.send('Page.captureScreenshot', { format: 'png', clip: { ...rect, scale: 2 } }); (await import('node:fs')).writeFileSync('work/shots/104-tip.png', Buffer.from(res.data, 'base64')); console.log('shot ok', JSON.stringify(rect)); }
}