import re
c = open('repo/assets/js/constant.min.js', encoding='utf-8').read()
i = c.find('银怀表')
print(repr(c[max(0,i-260):i+260]))
