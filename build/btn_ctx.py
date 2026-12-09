import re
s = open('repo/index.html', encoding='utf-8').read()
for m in list(re.finditer('攻击敌人', s))[:4]:
    print(repr(s[max(0,m.start()-150):m.start()+40]))
