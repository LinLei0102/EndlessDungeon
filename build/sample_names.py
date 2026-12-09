import json, random
m = json.load(open('work/name_zh.json', encoding='utf-8'))
items = list(m.items())
random.seed(7)
for en, zh in random.sample(items, 30):
    print(en, '->', zh)
