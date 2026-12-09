export default async function ({ c, evaluate, shot, sleep }) {
  const ev = evaluate;
  await ev(`(() => { window.__logs=[]; const oe=console.error, ow=console.warn; console.error=(...a)=>{window.__logs.push('E:'+a.map(String).join(' '));oe(...a)}; console.warn=(...a)=>{window.__logs.push('W:'+a.map(String).join(' '));ow(...a)}; window.addEventListener('error', ev2=>window.__logs.push('ERR:'+(ev2.message||'')+' @'+(ev2.filename||''))); window.addEventListener('unhandledrejection', ev2=>window.__logs.push('REJ:'+String(ev2.reason).slice(0,200))); return 1; })()`);
  const click = (sel) => ev(`(() => { const e=document.querySelector(${JSON.stringify(sel)}); if(!e) return 'MISSING'; e.click(); return 'ok'; })()`);
  const setVal = (sel, v) => ev(`(() => { const e=document.querySelector(${JSON.stringify(sel)}); if(!e) return 'MISSING'; e.value=${JSON.stringify(v)}; e.dispatchEvent(new Event('input',{bubbles:true})); e.dispatchEvent(new Event('change',{bubbles:true})); return 'ok'; })()`);
  await click('#new-game'); await click('#gender-male-link'); await setVal('#user-name','Tester');
  await click('#play-button');
  await sleep(3000);
  console.log('logs', JSON.stringify(await ev(`(window.__logs||[]).slice(0,25)`)));
  console.log('body classes', await ev(`document.body.className`));
  console.log('loading', await ev(`document.querySelector('#modalLoading') ? document.querySelector('#modalLoading').className : 'none'`));
  console.log('html snippet', (await ev(`document.querySelector('#wrapper') ? document.querySelector('#wrapper').className : 'no wrapper'`)));
  console.log('visible text', (await ev(`document.body.innerText.slice(0,300)`)));
  await shot('11-after-play');
}