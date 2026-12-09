import { bootGame } from './boot.mjs';
export default async function (ctx) {
  const { evaluate: ev, sleep, shot } = ctx;
  if (await ev("!!document.querySelector('#modalLoginForm.show')")) await bootGame(ctx);
  await ev('window.__kidSave && window.__kidSave()'); await sleep(1000);
  const res = await ev(`(() => {
    const raw = localStorage.getItem('hero');
    let keyLen = parseInt(raw.slice(-2), 16);
    const keyData = raw.slice(0, keyLen);
    const body = raw.slice(keyLen).slice(0, -2);
    const o = JSON.parse(CryptoJS.AES.decrypt(body, keyData).toString(CryptoJS.enc.Utf8));
    o.maxFloor = 700; o.floor = 700; o.totalFloor = 7000; o.heroLevel = 120; o.weaponLevel = 30;
    o.coin = '1e15'; o.orbs = '5000000'; o.soul = '200000'; o.spiritStone = '5000'; o.partnerFragment = '2000';
    o.clover = '100000'; o.blueprint = '500'; o.sphere = '1000'; o.dpc = '1e9'; o.dps = '1e10'; o.totalDps = '1e10';
    o.countAnomaly = 0; o.logAnomaly = [];
    const json = JSON.stringify(o);
    const newRaw = keyData + CryptoJS.AES.encrypt(json, keyData).toString() + keyLen.toString(16);
    localStorage.setItem('hero', newRaw);
    return { ok: true, len: newRaw.length };
  })()`);
  console.log('patched', JSON.stringify(res));
  await ev('location.reload()');
  await sleep(6000);
  const st = await ev('({ coin: (document.querySelector("#hero-coin")||{}).innerText, body: document.body.innerText.slice(0,120).replace(/\\n/g," | ") })');
  console.log('after reload', JSON.stringify(st));
  for (const id of ['tavern','shop','tower','gods','achievement','statistic','house','barracks','companion','gallery','warehouse','cave']) {
    await ev('(() => { const e=document.querySelector(' + JSON.stringify('#'+id+' .nav-link') + '); if(e) e.click(); return 1; })()');
    await sleep(900);
    await shot('80-' + id);
  }
}