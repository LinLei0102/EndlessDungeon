import re, json, subprocess
src = open('repo/assets/js/constant.min.js', encoding='utf-8').read()
names = re.findall(r'name:\s*"([^"]*)"', src)
en = [n for n in names if re.search(r'[A-Za-z]{2,}', n)]
print('still english names in patched constant:', len(en))
print(json.dumps(sorted(set(en))[:120], ensure_ascii=False))
h = open('repo/index.html', encoding='utf-8').read()
paras = re.findall(r'>([^<>]{40,})<', h)
enp = [p.strip() for p in paras if re.search(r'[A-Za-z]{3,}\s+[A-Za-z]{3,}\s+[A-Za-z]{3,}', p)]
print('english paragraphs in html:', len(enp))
for p in enp[:5]: print('  ', p[:100])
