export default async function (ctx) {
  const { c, evaluate: ev, sleep, shot } = ctx;
  await ev('(() => { const m=document.querySelector("#modalLoginForm"); if(m){ m.classList.add("show"); m.style.display="block"; } const fl=document.querySelector("#first-layer-div"); if(fl) fl.classList.add("d-none"); const sl=document.querySelector("#second-layer-div"); if(sl) sl.classList.remove("d-none"); return 1; })()');
  await sleep(500);
  await ev('(() => { const e=document.querySelector("#detail-cloud-info"); if(e) e.click(); return 1; })()');
  await sleep(900);
  console.log('TEXT', await ev('(() => { const m=document.querySelector("#modalNotification"); return m && m.classList.contains("show") ? m.innerText.replace(/\\n/g," | ") : "none"; })()'));
  const rect = await ev('(() => { const m=document.querySelector("#modalNotification"); if(!m) return null; const r=m.querySelector(".modal-content").getBoundingClientRect(); return {x:Math.round(r.x),y:Math.round(r.y),width:Math.round(r.width),height:Math.round(r.height)}; })()');
  if (rect) {
    const res = await c.send('Page.captureScreenshot', { format: 'png', clip: { x: rect.x-8, y: rect.y-8, width: rect.width+16, height: rect.height+16, scale: 2 } });
    (await import('node:fs')).writeFileSync('work/shots/102-cloudinfo.png', Buffer.from(res.data, 'base64'));
    console.log('shot ok');
  }
}