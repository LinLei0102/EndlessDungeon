s = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for k in ['Success steal', '窃取成功', 'Success convert', '转化成功']:
    print(k, '->', s.count(k))
