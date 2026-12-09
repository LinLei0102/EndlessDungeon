import re
for f in ['repo/orig/index.html', 'repo/orig/game.min.js', 'repo/orig/constant.min.js']:
    s = open(f, encoding='utf-8').read()
    i = s.find('Please input your email and password')
    if i >= 0:
        print('==', f, i)
        print(repr(s[max(0,i-400):i+700]))
