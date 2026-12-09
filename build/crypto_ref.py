import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
i = j.find('var encryptData')
print('ENC:', j[i:i+420])
print('CryptoJS refs:', len(re.findall(r'CryptoJS', j)))
for m in list(re.finditer(r'CryptoJS', j))[:5]:
    print('  ', repr(j[max(0,m.start()-60):m.start()+40]))
print('var CryptoJS decl in game?', 'var CryptoJS' in j)
