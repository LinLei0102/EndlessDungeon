import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for pat in [r'"Sell"', r"'Sell'", r'Sell\"\+', r'Sell \'\+', r'sellText']:
    for m in list(re.finditer(pat, j))[:3]:
        print(pat, '|', repr(j[max(0,m.start()-150):m.start()+70]))
