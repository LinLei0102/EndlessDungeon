export default async function ({ c, evaluate, shot, sleep }) {
  const click = (sel) => evaluate(`(() => { const e=document.querySelector(${JSON.stringify(sel)}); if(!e) return 'MISSING'; e.click(); return 'ok'; })()`);
  const setVal = (sel, v) => evaluate(`(() => { const e=document.querySelector(${JSON.stringify(sel)}); if(!e) return 'MISSING'; e.value=${JSON.stringify(v)}; e.dispatchEvent(new Event('input',{bubbles:true})); e.dispatchEvent(new Event('change',{bubbles:true})); return 'ok'; })()`);
  const step = async (name, fn) => { const r = await fn(); console.log(name, JSON.stringify(r)); await sleep(900); };
  await step('click new game', () => click('#new-game-link'));
  await step('set name', () => setVal('#user-name', 'Tester'));
  await step('click play', () => click('#play-button'));
  await sleep(1500);
  console.log('modals after play', JSON.stringify(await evaluate(`[...document.querySelectorAll('.modal.show')].map(e=>e.id)`)));
  await step('shot3', () => shot('03-after-play'));
  await step('set kingdom', () => setVal('#kingdom-name', 'TesterKing'));
  await step('save kingdom', () => click('#save-kingdom-name-button'));
  await sleep(2000);
  console.log('modals2', JSON.stringify(await evaluate(`[...document.querySelectorAll('.modal.show')].map(e=>e.id)`)));
  await step('shot4', () => shot('04-after-kingdom'));
}