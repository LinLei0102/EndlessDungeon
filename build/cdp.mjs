import { spawn } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';

const EDGE = 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe';
const PORT = 9333;
const OUT = 'work/shots';
fs.mkdirSync(OUT, { recursive: true });

const sleep = (ms) => new Promise(r => setTimeout(r, ms));

export async function boot(url) {
  const proc = spawn(EDGE, ['--headless=new','--disable-gpu','--no-first-run','--no-default-browser-check',
    '--disable-features=Translate','--window-size=1600,1000',
    `--remote-debugging-port=${PORT}`,
    '--user-data-dir=' + path.resolve('work/.edge-profile'),
    '--allow-file-access-from-files', url], { stdio: 'ignore' });
  let targets = null;
  for (let i = 0; i < 60; i++) {
    try { const r = await fetch(`http://127.0.0.1:${PORT}/json/list`); targets = await r.json(); break; } catch { await sleep(300); }
  }
  if (!targets) throw new Error('no devtools');
  const page = targets.find(t => t.type === 'page');
  const ws = new WebSocket(page.webSocketDebuggerUrl);
  await new Promise((res, rej) => { ws.onopen = res; ws.onerror = rej; });
  let id = 0; const pending = new Map();
  const events = [];
  ws.onmessage = (ev) => {
    const msg = JSON.parse(ev.data);
    if (msg.id && pending.has(msg.id)) { const { res, rej } = pending.get(msg.id); pending.delete(msg.id); msg.error ? rej(new Error(JSON.stringify(msg.error))) : res(msg.result); }
    else if (msg.method) events.push(msg);
  };
  const send = (method, params = {}) => new Promise((res, rej) => { const i = ++id; pending.set(i, { res, rej }); ws.send(JSON.stringify({ id: i, method, params })); });
  await send('Runtime.enable'); await send('Page.enable'); await send('Log.enable');
  try { await send('Network.enable'); await send('Network.setCacheDisabled', { cacheDisabled: true }); await send('Network.setBlockedURLs', { urls: ['mailto:*', 'tel:*', 'sms:*'] }); } catch {}
  try { await send('Page.addScriptToEvaluateOnNewDocument', { source: "(function(){\n  window.__blockedExternal = [];\n  function blocked(u){ return typeof u === 'string' && /^(mailto|tel|sms|magnet):/i.test(u); }\n  var ow = window.open;\n  window.open = function(u){ if(blocked(u)){ window.__blockedExternal.push(u); return null; } return ow.apply(window, arguments); };\n  document.addEventListener('click', function(e){\n    var a = e.target && e.target.closest ? e.target.closest('a[href]') : null;\n    if(a){ var h = a.getAttribute('href') || ''; if(blocked(h)){ window.__blockedExternal.push(h); e.preventDefault(); e.stopPropagation(); } }\n  }, true);\n})();" }); } catch {}
  try { await send('Page.reload', { ignoreCache: true }); } catch {}
  return { proc, ws, send, events, close: () => { try { ws.close(); } catch {} try { proc.kill(); } catch {} } };
}

export async function evaluate(c, expr, awaitPromise = true) {
  const r = await c.send('Runtime.evaluate', { expression: expr, awaitPromise, returnByValue: true, userGesture: true });
  if (r.exceptionDetails) throw new Error(r.exceptionDetails.text + ' ' + JSON.stringify(r.exceptionDetails.exception?.description||'').slice(0,300));
  return r.result.value;
}

export async function shot(c, name) {
  const r = await c.send('Page.captureScreenshot', { format: 'png' });
  const p = path.join(OUT, name + '.png');
  fs.writeFileSync(p, Buffer.from(r.data, 'base64'));
  return p;
}

export { sleep };