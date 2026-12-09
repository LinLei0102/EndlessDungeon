export default async function ({ c, evaluate, shot, sleep }) {
  const ev = evaluate;
  await ev(`(() => { window.__logs=[]; const oe=console.error, ow=console.warn; console.error=(...a)=>{window.__logs.push('E:'+a.map(String).join(' '));oe(...a)}; console.warn=(...a)=>{window.__logs.push('W:'+a.map(String).join(' '));ow(...a)}; window.addEventListener('error', e=>window.__logs.push('ERR:'+(e.message||'')+' @'+(e.filename||'').split('/').pop()+':'+e.lineno)); window.addEventListener('unhandledrejection', e=>window.__logs.push('REJ:'+String(e.reason).slice(0,160))); return 1; })()`);
  const click = (sel) => ev(`(() => { const e=document.querySelector(${JSON.stringify(sel)}); if(!e) return 'MISSING'; e.click(); return 'ok'; })()`);
  const setVal = (sel, v) => ev(`(() => { const e=document.querySelector(${JSON.stringify(sel)}); if(!e) return 'MISSING'; e.value=${JSON.stringify(v)}; e.dispatchEvent(new Event('input',{bubbles:true})); return 'ok'; })()`);
  await click('#new-game'); await click('#gender-male-link'); await setVal('#user-name','测试'); await click('#play-button'); await sleep(2500);
  console.log('logs', JSON.stringify(await ev(`(window.__logs||[]).slice(0,20)`)));
  console.log('main html', (await ev(`document.querySelector('#content-wrapper, #content, .container-fluid') ? (document.querySelector('.container-fluid').innerText||'').slice(0,200) : 'none'`)));
  await shot('23-zh-error');
  await click('#skip-story-button'); await sleep(1500);
  console.log('logs2', JSON.stringify(await ev(`(window.__logs||[]).slice(0,20)`)));
  await click('#modalConfirmation-yes-button').catch(()=>{});
  const ids = await ev(`[...document.querySelectorAll('.modal.show')].map(m=>m.id)`);
  console.log('modals', JSON.stringify(ids));
  await shot('24-zh-after-skip');
}