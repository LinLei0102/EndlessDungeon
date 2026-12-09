import json, re, subprocess
def tokens(path):
    return json.loads(subprocess.check_output(['node', 'work/tokens.mjs', path]))
out = {}
for f in ['repo/assets/js/game.min.js','repo/assets/js/constant.min.js']:
    for t in tokens(f):
        v = t['value']
        if re.search(r'[\u4e00-\u9fff]', v) and re.search(r'(?<![A-Za-z])[A-Za-z]{2,}(?![A-Za-z])', v):
            w = re.findall(r'(?<![A-Za-z])[A-Za-z]{2,}(?![A-Za-z])', v)
            w = [x for x in w if x not in ('DPC','DPS','HP','Exp','Lv','SSS','VIP','UTC','ID','Pcs','Sec','Min','Max','Coin','Orbs','Soul','Token','Discord','Kuro','Kuropone','Zykooo','Cookie','Google','PlayFab','iOS','Android')]
            if w: out[v[:160]] = sorted(set(w))[:6]
print(len(out))
for k, v in list(out.items())[:60]: print(v, '|', k[:130].replace('\n',' '))
