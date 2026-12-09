import re
c = open('repo/assets/js/constant.min.js', encoding='utf-8').read()
i = c.find('"Yongki"')
# 往前找变量声明
seg = c[max(0,i-12000):i]
m = list(re.finditer(r'(const|var|let)\s+(\w+)\s*=', seg))
print('decls:', [x.group(2) for x in m][-5:])
k = c.rfind('master', 0, i)
print('nearest master:', c[k:k+40])
