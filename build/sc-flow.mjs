export default async function ({ c, evaluate, shot, sleep }) {
  const ev = evaluate;
  const click = (sel) => ev(`(() => { const e=document.querySelector(${JSON.stringify(sel)}); if(!e) return 'MISSING'; e.click(); return 'ok'; })()`);
  const setVal = (sel, v) => ev(`(() => { const e=document.querySelector(${JSON.stringify(sel)}); if(!e) return 'MISSING'; e.value=${JSON.stringify(v)}; e.dispatchEvent(new Event('input',{bubbles:true})); e.dispatchEvent(new Event('change',{bubbles:true})); return 'ok'; })()`);
  const state = () => ev(`(() => { const ms=[...document.querySelectorAll('.modal.show')].map(m=>({id:m.id, btns:[...m.querySelectorAll('button')].filter(b=>b.offsetParent).map(b=>b.id+':'+b.innerText.trim())})); return { modals: ms, sidebar: document.querySelector('#accordionSidebar').className.includes('d-none') ? 'hidden':'shown' }; })()`);
  await click('#new-game');
  await click('#gender-male-link');
  await setVal('#user-name','Tester');
  await sleep(300);
  console.log('gender val', await ev(`document.querySelector('#user-gender').value`));
  await click('#play-button');
  await sleep(2500);
  console.log('t1', JSON.stringify(await state()));
  if (await ev(`!!document.querySelector('#kingdom-name')`)) { await setVal('#kingdom-name','TesterKing'); await click('#save-kingdom-name-button'); await sleep(2000); }
  console.log('t2', JSON.stringify(await state()));
  for (let i=0;i<10;i++){
    const s = await state();
    if (!s.modals.length) break;
    const m = s.modals[s.modals.length-1];
    const cand = m.btns.filter(b=>!b.startsWith('modal-close') && !b.includes('No,') && !b.includes('Cancel'));
    const pick = cand.slice(-1)[0];
    if (!pick) { console.log('nobtn', m.id, JSON.stringify(m.btns)); break; }
    console.log('click', pick, 'in', m.id);
    await ev(`document.getElementById(${JSON.stringify(pick.split(':')[0])}).click()`);
    await sleep(1500);
  }
  console.log('t3', JSON.stringify(await state()));
  await shot('10-after-start');
}