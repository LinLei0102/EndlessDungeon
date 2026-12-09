import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
i = j.find('appendPartnerStatDiv += ')
seg = j[i-200:i+4200]
# 抽出其中的可见文案
texts = re.findall(r'[>]([A-Za-z][^<>$\']{2,40})', seg)
print('inline texts:', texts[:20])
for m in re.finditer(r"\'([^\']{0,40}?)[:：]", seg):
    t = m.group(1)
    if re.fullmatch(r'[\sA-Za-z()+\-\.&nbsp;]*', t) and t.strip():
        print('label:', repr(t))
