export default async function (ctx) {
  const { c, evaluate: ev, sleep } = ctx;
  await ev("(() => { const d=document.createElement('div'); d.id='__tipdemo'; d.style.cssText='position:fixed;left:40px;top:60px;max-width:620px;background:#5b21b6;color:#fff;padding:16px 18px;border-radius:8px;font-family:inherit;font-size:14px;line-height:1.7;z-index:99999'; d.innerHTML=masterTutorialStep[0].tooltip; document.body.appendChild(d); return 1; })()");
  await sleep(500);
  const rect = await ev("(() => { const r=document.getElementById('__tipdemo').getBoundingClientRect(); return {x:Math.round(r.x)-8,y:Math.round(r.y)-8,width:Math.round(r.width)+16,height:Math.round(r.height)+16}; })()");
  const res = await c.send('Page.captureScreenshot', { format: 'png', clip: { ...rect, scale: 2 } });
  (await import('node:fs')).writeFileSync('work/shots/105-tip0.png', Buffer.from(res.data, 'base64'));
  console.log('shot', JSON.stringify(rect));
}