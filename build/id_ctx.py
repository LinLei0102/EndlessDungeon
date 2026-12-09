import re
o = open('repo/orig/game.min.js', encoding='utf-8').read()
p = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for i in ['stat-highest-floor', 'hero-orbs', 'temp-bonus-shop-coin-time']:
    m = re.search(r'.{60}"%s".{40}' % re.escape(i), o, re.S)
    print('ORIG|', repr(m.group(0)) if m else 'none')
    # 在 patched 中找对应的中文
    if m:
        key = m.group(0)
        print('---')
