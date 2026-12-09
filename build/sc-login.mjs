export default async function (ctx) {
  const { evaluate: ev, sleep, shot } = ctx;
  await ev('(() => { const e=document.querySelector("#new-game"); if(e) e.click(); return 1; })()');
  await sleep(1200);
  const ph = await ev('[\'#user-email\',\'#user-password\',\'#user-confirm-password\',\'#user-name\'].map(s=>{const e=document.querySelector(s);return s+"="+(e?e.placeholder:"?");})');
  console.log('PLACEHOLDERS', JSON.stringify(ph));
  console.log('TITLES', JSON.stringify(await ev('[\'#new-game\',\'#load-game\',\'#back-login-div\',\'#play-button\'].map(s=>{const e=document.querySelector(s);return s+"="+(e?(e.title||e.alt||""):"?");})')));
  await shot('99-login-zh');
}