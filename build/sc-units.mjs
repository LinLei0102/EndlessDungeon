export default async function (ctx) {
  const { c, evaluate: ev, sleep, shot } = ctx;
  const closeAll = async () => { for (let i=0;i<5;i++){ const r = await ev('(() => { const m=[...document.querySelectorAll(".modal.show")]; if(!m.length) return 0; const b=m[m.length-1].querySelector("button"); if(b) b.click(); return 1; })()'); if(!r) break; await sleep(400); } };
  await c.send('Page.navigate', { url: 'http://127.0.0.1:8898/__seed.html' }); await sleep(2000);
  await c.send('Page.navigate', { url: 'http://127.0.0.1:8898/index.html' }); await sleep(8000);
  console.log('OFFLINE', await ev('(() => { const m=document.querySelector("#modalOfflineForm"); return m && m.classList.contains("show") ? m.innerText.replace(/\\n/g," | ") : "none"; })()'));
  await closeAll();
  await ev('(() => { const li=document.querySelector("#shop"); const a=li&&li.querySelector("a"); (a||li).click(); return 1; })()');
  await sleep(2500);
  console.log('SHOP', await ev('(() => { const d=document.querySelector("#shop-area-div"); return d ? d.innerText.replace(/\\n/g," | ").slice(0,400) : "missing"; })()'));
  console.log('SHOP_BROKEN', JSON.stringify(await ev('[...document.images].filter(i=>i.offsetParent && (!i.complete||i.naturalWidth===0)).map(i=>i.getAttribute("src"))')));
  await shot('96-shop');
  await closeAll();
  await ev('(() => { const li=document.querySelector("#warehouse"); const a=li&&li.querySelector("a"); (a||li).click(); return 1; })()');
  await sleep(2000);
  console.log('WAREHOUSE', await ev('(() => { const d=document.querySelector("#warehouse-area-div"); return d ? d.innerText.replace(/\\n/g," | ").slice(0,300) : "missing"; })()'));
  await shot('96-warehouse');
}