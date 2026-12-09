import re
p = open('repo/assets/js/game.min.js', encoding='utf-8').read()
# 找 componentAction 的第一个参数里含中文的
bad = re.findall(r'componentAction\s*\(\s*"([^"]*[\u4e00-\u9fff][^"]*)"', p)
print('componentAction ids with CJK:', len(bad), bad[:8])
ids = re.findall(r'id="([^"]*[\u4e00-\u9fff][^"]*)"', p)
print('html ids with CJK in js templates:', len(ids), ids[:5])
h = open('repo/index.html', encoding='utf-8').read()
ids2 = re.findall(r'id="([^"]*[\u4e00-\u9fff][^"]*)"', h)
print('html ids with CJK:', len(ids2), ids2[:5])
