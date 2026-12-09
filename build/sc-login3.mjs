export default async function (ctx) {
  const { c, evaluate: ev, sleep, shot } = ctx;
  const ok = await ev(`(() => {
    const m=document.querySelector('#modalLoginForm'); if(!m) return 'no modal';
    document.querySelectorAll('.modal.show').forEach(x=>{ if(x!==m){x.classList.remove('show'); x.style.display='none';} });
    m.classList.add('show'); m.style.display='block';
    const fl=document.querySelector('#first-layer-div'); if(fl) fl.classList.add('d-none');
    const sl=document.querySelector('#second-layer-div'); if(sl) sl.classList.remove('d-none');
    ['second-layer-a-div','second-layer-c-div','second-layer-d-div','cloud-save-switch-div'].forEach(id=>{const e=document.getElementById(id); if(e) e.classList.remove('d-none');});
    return 'shown';
  })()`);
  console.log('force', ok);
  await sleep(600);
  const rect = await ev(`(() => { const r=document.querySelector('#modalLoginForm .modal-content').getBoundingClientRect(); return {x:Math.round(r.x),y:Math.round(r.y),width:Math.round(r.width),height:Math.round(r.height)}; })()`);
  console.log('rect', JSON.stringify(rect));
  const res = await c.send('Page.captureScreenshot', { format: 'png', clip: { x: rect.x-10, y: rect.y-10, width: rect.width+20, height: rect.height+20, scale: 2 } });
  (await import('node:fs')).writeFileSync('work/shots/101-login-crop.png', Buffer.from(res.data, 'base64'));
  console.log('saved');
}