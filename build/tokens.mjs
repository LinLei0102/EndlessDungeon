import * as acorn from 'acorn';
import fs from 'node:fs';
const file = process.argv[2];
const src = fs.readFileSync(file, 'utf8');
const toks = [];
const t = acorn.tokenizer(src, { ecmaVersion: 'latest', allowHashBang: true });
let tk;
while ((tk = t.getToken()).type !== acorn.tokTypes.eof) {
  if (tk.type === acorn.tokTypes.string) {
    toks.push({ start: tk.start, end: tk.end, raw: src.slice(tk.start, tk.end), value: tk.value });
  }
}
process.stdout.write(JSON.stringify(toks));
