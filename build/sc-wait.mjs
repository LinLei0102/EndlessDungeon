export default async function ({ c, evaluate, shot, sleep }) {
  const ev = evaluate;
  const click = (sel) => ev(`(() => { const e=document.querySelector(${JSON.stringify(sel)}); if(!e) return 'MISSING'; e.click(); return 'ok'; })()`);
  const setVal = (sel, v) => ev(`(() => { const e=document.querySelector(${JSON.stringify(sel)}); if(!e) return 'MISSING'; e.value=${JSON.stringify(v)}; e.dispatchEvent(new Event('input',{bubbles:true})); return 'ok'; })()`);
  await click('#new-game'); await click('#gender-male-link'); await setVal('#user-name','测试'); await click('#play-button');
  for (let i=0;i<12;i++){
    await sleep(2500);
    const st = await ev(`(() => ({ load: document.querySelector('#modalLoading') ? getComputedStyle(document.querySelector('#modalLoading')).display : 'none', txt: document.body.innerText.replace(/\s+/g,' ').slice(0,160), side: !document.querySelector('#accordionSidebar').className.includes('d-none') }))()`);
    console.log(i, JSON.stringify(st));
    if (!st.txt.includes('载入') ) break;
  }
  await shot('25-zh-loaded');
}