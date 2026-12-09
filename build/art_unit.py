import re
c = open('repo/orig/constant.min.js', encoding='utf-8').read()
m = re.search(r'name: "Billionaire Timer"|Billionaire', c)
i = c.find('Billionaire')
print(repr(c[max(0,i-260):i+260]))
print('--- unit fields sample ---')
print(sorted(set(re.findall(r'unit: "([^"]+)"', c)))[:30])
