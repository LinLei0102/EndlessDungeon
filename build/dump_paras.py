import re, json
h = open('repo/index.html', encoding='utf-8').read()
paras = re.findall(r'>([^<>]{25,})<', h)
enp = [p.strip() for p in paras if re.search(r'[A-Za-z]{3,}\s+[A-Za-z]{3,}\s+[A-Za-z]{3,}', p)]
uniq = []
for p in enp:
    if p not in uniq: uniq.append(p)
json.dump(uniq, open('work/en_paras.json','w',encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(uniq))
for p in uniq: print('---', p[:400])
