import re
h = open('repo/index.html', encoding='utf-8').read()
i = h.find('These Services do not address')
print(repr(h[i-30:i+700]))
j = h.find('Sell &amp; Upgrade Equipment')
print(repr(h[j-200:j+60]))
