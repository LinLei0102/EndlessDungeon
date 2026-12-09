import re
c = open('repo/assets/js/constant.min.js', encoding='utf-8').read()
for zh in ['巴扬卡拉','韦斯特林','塞诺帕蒂','阿兹特克','珀耳塞福涅','赫柏','堤喀']:
    for m in re.finditer(re.escape(zh), c):
        print(zh, '|', repr(c[max(0,m.start()-80):m.start()+60]))
        break
