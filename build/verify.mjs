import { bootGame } from './boot.mjs';
import fs from 'node:fs';

const MENUS = ['dungeon','artifact','warehouse','tower','barracks','house','bank','companion','tavern','cave','canteen','gods','pet','profile','daily-check-in','leaderboard','daily-task','achievement','gallery','statistic','shop','coupon','credits','tutorial','setting','support','contact-dev','privacy-policy','save-game','export-import','clear-game'];

function latinWords(txt) { const o = {}; const re = /[A-Za-z][A-Za-z'&.-]{1,}/g; let m; while ((m = re.exec(txt))) { o[m[0]] = (o[m[0]] || 0) + 1; } return o; }

export default async function (ctx) {
  const { evaluate: ev, sleep, shot } = ctx;
  if (await ev("!!document.querySelector('#modalLoginForm.show')")) { await bootGame(ctx); }
  const report = { menus: {}, shots: [] };
  for (const id of MENUS) {
    const sel = '#' + id + ' .nav-link';
    const clicked = await ev('(() => { const e = document.querySelector(' + JSON.stringify(sel) + '); if (!e) return false; e.click(); return true; })()');
    await sleep(800);
    const txt = await ev("document.body.innerText");
    report.menus[id] = { clicked: clicked, full: txt, words: latinWords(txt) };
    if (['dungeon','artifact','tower','tavern','cave','shop','gods','achievement','statistic','setting','house','barracks','companion','gallery','credits','profile','daily-task','leaderboard','coupon','canteen','pet','daily-check-in','warehouse','bank'].includes(id)) {
      report.shots.push(await shot('40-' + id));
    }
  }
  fs.writeFileSync('work/report.json', JSON.stringify(report, null, 1), 'utf8');
  const agg = {};
  for (const id in report.menus) for (const w in report.menus[id].words) agg[w] = (agg[w] || 0) + report.menus[id].words[w];
  console.log('UNIQUE_LATIN', Object.keys(agg).length);
  console.log(JSON.stringify(Object.entries(agg).sort((a,b)=>b[1]-a[1]).slice(0, 400)));
  console.log('shots', report.shots.length);
}