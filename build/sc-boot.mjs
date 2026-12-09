import { bootGame } from './boot.mjs';
export default async function (ctx) {
  const r = await bootGame(ctx);
  console.log('state', JSON.stringify(r));
  await ctx.shot('30-zh-main');
}