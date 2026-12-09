import re, json
s = open('repo/assets/js/game.min.js', encoding='utf-8').read()
m = re.search(r'var __zhImgMap=(\{.*?\});', s, re.S)
d = json.loads(m.group(1))
for k in ['毛蕊花','薄荷','薰衣草','迷迭香','芸香']:
    print(k, '->', d.get(k))
print('total', len(d))
