p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()
for k in ['document.write("<scr', '__zhNoCrypto', '存档加密库', '当前没有可导出的存档']:
    print(k, '->', s.count(k))
print('head:', s[:130])
