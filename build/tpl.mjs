import * as acorn from 'acorn';
import fs from 'node:fs';
const file = process.argv[2];
const src = fs.readFileSync(file, 'utf8');
const t = acorn.tokenizer(src, { ecmaVersion: 'latest', allowHashBang: true });
let tk; let n = 0; let samples = [];
while ((tk = t.getToken()).type !== acorn.tokTypes.eof) {
  if (tk.type === acorn.tokTypes.template) {
    n++;
    const raw = src.slice(tk.start, tk.end);
    if (samples.length < 5) samples.push(raw.slice(0, 80));
  }
}
console.log(JSON.stringify({ templateParts: n, samples }));
