export default async function (ctx) {
  const { c, evaluate: ev, sleep } = ctx;
  const btn = await ev("(() => { const e=document.querySelector('#dpc-button'); return e ? e.innerText.trim() : 'missing'; })()");
  console.log('BUTTON', JSON.stringify(btn));
  const tip = await ev("(() => { try { return masterTutorialStep[0].tooltip; } catch(e) { return 'ERR'; } })()");
  console.log('TIP', JSON.stringify(tip).slice(0, 400));
  await ev("(() => { const d=document.createElement('div'); d.id='__tipdemo'; d.style.cssText='position:fixed;left:40px;top:60px;max-width:620px;background:#5b21b6;color:#fff;padding:16px 18px;border-radius:8px;font-size:14px;line-height:1.7;z-index:99999'; d.innerHTML=masterTutorialStep[0].tooltip; document.body.appendChild(d); return 1; })()");
  await sleep(400);
  const rect = await ev("(() => { const r=document.getElementById('__tipdemo').getBoundingClientRect(); return {x:Math.round(r.x)-8,y:Math.round(r.y)-8,width:Math.round(r.width)+16,height:Math.round(r.height)+16}; })()");
  const res = await c.send('Page.captureScreenshot', { format: 'png', clip: { ...rect, scale: 2 } });
  (await import('node:fs')).writeFileSync('work/shots/106-tip-new.png', Buffer.from(res.data, 'base64'));
  console.log('shot');
}