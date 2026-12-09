import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for m in list(re.finditer(r"arrayShopData\[a\]\.bonusValue\+'(.*?)'", j))[:10]:
    print(repr(m.group(1)[:60]))
print('---- duration ----')
for m in list(re.finditer(r"arrayShopData\[a\]\.duration\+' ?'\+arrayShopData\[a\]\.unit\+'(.*?)'", j))[:5]:
    print(repr(m.group(1)[:60]))
