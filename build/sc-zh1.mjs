export default async function ({ c, evaluate, shot, sleep }) {
  const ev = evaluate;
  const click = (sel) => ev(`(() => { const e=document.querySelector(${JSON.stringify(sel)}); if(!e) return 'MISSING'; e.click(); return 'ok'; })()`);
  const setVal = (sel, v) => ev(`(() => { const e=document.querySelector(${JSON.stringify(sel)}); if(!e) return 'MISSING'; e.value=${JSON.stringify(v)}; e.dispatchEvent(new Event('input',{bubbles:true})); e.dispatchEvent(new Event('change',{bubbles:true})); return 'ok'; })()`);
  console.log('title', await ev('document.title'));
  console.log('modal text', (await ev(`document.querySelector('#modalLoginForm').innerText.slice(0,200)`)));
  await shot('20-zh-start');
  await click('#new-game'); await click('#gender-male-link'); await setVal('#user-name','测试');
  console.log('gender label', await ev(`document.querySelector('#label-title').innerText`));
  await click('#play-button'); await sleep(3000);
  await shot('21-zh-prolog');
  console.log('prolog', (await ev(`document.body.innerText.slice(0,260)`)));
  await click('#skip-story-button'); await sleep(2000);
  console.log('after skip', (await ev(`document.body.innerText.slice(0,400)`)));
  await shot('22-zh-main');
}