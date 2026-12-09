import json, re
zh = json.load(open('work/tips_zh.json.tmp', encoding='utf-8'))
c = open('repo/orig/constant.min.js', encoding='utf-8').read()
i = c.find('const masterTutorialStep')
seg = c[i:i+40000]
orig = re.findall(r"tooltip: '((?:[^'\\]|\\.)*)'", seg)
print('orig', len(orig), 'zh', len(zh))
out = {}
IMG = re.compile(r'<img[^>]*></img>')
bad = 0
for n, t in enumerate(orig):
    tr = zh[n]
    imgs = IMG.findall(t)
    need = len(re.findall(r'\{\{I\d+\}\}', tr))
    if need != len(imgs):
        print('IMG MISMATCH', n, 'need', need, 'have', len(imgs)); bad += 1; continue
    for k, img in enumerate(imgs):
        tr = tr.replace('{{I%d}}' % k, img)
    out[t] = tr
print('mapped', len(out), 'bad', bad)
json.dump(out, open('work/tips_zh.json','w',encoding='utf-8'), ensure_ascii=False, indent=1)
