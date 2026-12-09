export default async function ({ c, evaluate, shot, sleep }) {
  const ev = evaluate;
  const click = (sel) => ev(`(() => { const e=document.querySelector(${JSON.stringify(sel)}); if(!e) return 'MISSING'; e.click(); return 'ok'; })()`);
  const setVal = (sel, v) => ev(`(() => { const e=document.querySelector(${JSON.stringify(sel)}); if(!e) return 'MISSING'; e.value=${JSON.stringify(v)}; e.dispatchEvent(new Event('input',{bubbles:true})); e.dispatchEvent(new Event('change',{bubbles:true})); return 'ok'; })()`);
  await click('#new-game'); await click('#gender-male-link'); await setVal('#user-name','Tester'); await click('#play-button'); await sleep(3000);
  const btns = await ev(`[...document.querySelectorAll('button,a,li')].filter(e=>e.offsetParent && e.innerText.trim().length<30).map(e=>(e.id||e.className).toString().slice(0,40)+'|'+e.innerText.trim())`);
  console.log(JSON.stringify(btns).slice(0,2500));
  const panels = await ev(`[...document.querySelectorAll('div[id]')].filter(e=>e.offsetParent && /story|prolog|tutor/i.test(e.id)).map(e=>e.id+' :: '+e.innerText.slice(0,60).replace(/\n/g,' / '))`);
  console.log(JSON.stringify(panels).slice(0,1500));
}