import re
p = open('repo/assets/js/constant.min.js', encoding='utf-8').read()
o = open('repo/orig/constant.min.js', encoding='utf-8').read()
for field in ['itemType','type','status']:
    print('==', field)
    print('  orig:', sorted(set(re.findall(r'\b%s: "([^"]*)"' % field, o)))[:14])
    print('  new :', sorted(set(re.findall(r'\b%s: "([^"]*)"' % field, p)))[:14])
