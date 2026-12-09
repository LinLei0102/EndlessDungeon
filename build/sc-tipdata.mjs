export default async function (ctx) {
  const { c, evaluate: ev, sleep } = ctx;
  const t = await ev("typeof masterTutorialStep");
  console.log('type', t);
  const tips = await ev("(() => { try { return masterTutorialStep.slice(0,3).map(s=>s.tooltip); } catch(e) { return 'ERR '+e; } })()");
  console.log('TIPS', JSON.stringify(tips).slice(0, 900));
  const imgs = await ev("(() => { try { return (masterTutorialStep[0].tooltip.match(/<img[^>]*>/g)||[]).length; } catch(e) { return -1; } })()");
  console.log('img tags in tip0', imgs);
}