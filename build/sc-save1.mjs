import { bootGame } from './boot.mjs';
export default async function (ctx) {
  const { evaluate: ev, sleep, shot } = ctx;
  if (await ev("!!document.querySelector('#modalLoginForm.show')")) await bootGame(ctx);
  await ev('window.__kidSave && window.__kidSave()');
  await sleep(1200);
  const info = await ev(`(() => {
    const raw = localStorage.getItem('hero');
    if (!raw) return { err: 'no save' };
    let lenStr = raw.slice(-2);
    let delim = raw.slice(-3).slice(0, -2);
    let isPipe = delim.localeCompare('|') === 0;
    let keyLen = isPipe ? parseInt(lenStr, 16) : parseInt(lenStr, 16);
    if (isNaN(keyLen)) return { err: 'bad len', lenStr: lenStr, delim: delim };
    const keyData = raw.slice(0, keyLen);
    const body = isPipe ? raw.slice(keyLen).slice(0, -3) : raw.slice(keyLen).slice(0, -2);
    let json = '';
    try { json = CryptoJS.AES.decrypt(body, keyData).toString(CryptoJS.enc.Utf8); } catch (e) { return { err: 'dec' }; }
    return { keyLen: keyLen, isPipe: isPipe, len: json.length, head: json.slice(0, 200) };
  })()`);
  console.log('saveinfo', JSON.stringify(info).slice(0, 700));
}