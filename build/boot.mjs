export async function bootGame(ctx, name='测试王国') {
  const { evaluate: ev, sleep } = ctx;
  const click = (sel) => ev('(() => { const e=document.querySelector(' + JSON.stringify(sel) + '); if(!e) return "MISSING"; e.click(); return "ok"; })()');
  const setVal = (sel, v) => ev('(() => { const e=document.querySelector(' + JSON.stringify(sel) + '); if(!e) return "MISSING"; e.value=' + JSON.stringify(v) + '; e.dispatchEvent(new Event("input",{bubbles:true})); e.dispatchEvent(new Event("change",{bubbles:true})); return "ok"; })()');
  const clickAny = async () => ev('(() => { const ms=[...document.querySelectorAll(".modal.show")]; if(!ms.length) return "done"; const m=ms[ms.length-1]; const bs=[...m.querySelectorAll("button")].filter(b=>b.offsetParent && b.id); const pick=bs.find(b=>/(ok|yes|play|close|continue|collect|skip|save-kingdom)/.test(b.id) && !/(no-button|cancel)/.test(b.id)) || bs[0]; if(!pick) return "nobtn:"+m.id; pick.click(); return m.id+" -> "+pick.id; })()');
  await click('#new-game');
  await click('#gender-male-link');
  await setVal('#user-name', '测评');
  await sleep(300);
  await click('#play-button');
  await sleep(2000);
  if (await ev('!!document.querySelector("#kingdom-name")')) {
    await setVal('#kingdom-name', name);
    await click('#save-kingdom-name-button');
    await sleep(1500);
  }
  await click('#skip-story-button');
  await sleep(800);
  await click('#skip-story-ok-button');
  await sleep(1500);
  for (let i = 0; i < 12; i++) {
    const r = await clickAny();
    if (r === 'done') break;
    console.log('  modal', r);
    await sleep(900);
  }
  for (let i = 0; i < 20; i++) {
    const coin = await ev('(() => { const e=document.querySelector("#hero-coin"); return e ? e.innerText.trim() : ""; })()');
    if (coin !== '') { console.log('  game live, coin=', coin); break; }
    await sleep(700);
  }
  return await ev('({ coin: document.querySelector("#hero-coin").innerText.trim(), stage: document.querySelector("#stage-text") ? document.querySelector("#stage-text").innerText : "" })');
}