export default async function (ctx) {
  const { evaluate: ev, sleep, shot } = ctx;
  console.log('url', await ev('location.pathname'));
  console.log('storage keys', JSON.stringify(await ev('Object.keys(localStorage)')));
  console.log('modal', await ev("(() => { const m=document.querySelector('#modalLoginForm'); return m ? m.className : 'none'; })()"));
  console.log('body', (await ev('document.body.innerText')).slice(0,300).replace(/\n/g,' | '));
  await shot('70-diagnose');
}