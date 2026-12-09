import re
c = open('repo/assets/js/constant.min.js', encoding='utf-8').read()
items = re.findall(r'name: "([^"]+)", itemType:', c)
en = sorted(set(n for n in items if re.search(r'[A-Za-z]{2,}', n)))
print('weapons/armor english:', len(en))
print(en)
pets = re.findall(r'name: "([^"]+)", description: "提升基础精英"', c)
print('pets english:', sorted(set(n for n in pets if re.search(r'[A-Za-z]{2,}', n))))
