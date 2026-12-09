import json
m = json.load(open('work/name_zh.json', encoding='utf-8'))
for n in ['Temperance','Gandalf','Zachariah','Octavian','Wilhelmine','Martha','Grace','Stacy','Bridget']:
    print(n, '->', m.get(n))
