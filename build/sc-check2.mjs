export default async function (ctx) {
  const { evaluate: ev, sleep } = ctx;
  const lab = await ev("(() => { const el=[...document.querySelectorAll('div')].find(e=>/产出：/.test(e.textContent)); return el ? el.innerText.slice(0,80) : 'none'; })()");
  console.log('LABEL', JSON.stringify(lab));
  const p = await ev("(() => { const m=[...document.querySelectorAll('.modal')].find(x=>/转生/.test(x.innerText) && x.querySelector('button')); return m ? m.innerText.slice(0,160) : 'none'; })()");
  console.log('PRESTIGE', JSON.stringify(p));
}