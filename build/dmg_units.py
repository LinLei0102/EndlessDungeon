import re
c = open('repo/assets/js/constant.min.js', encoding='utf-8').read()
for u in ['click','ms','min']:
    for m in re.finditer(r'name: "([^"]+)", description: "([^"]+)"[^}]*?descDamage: "%s"' % u, c):
        print(u, '|', m.group(1), '|', m.group(2))
