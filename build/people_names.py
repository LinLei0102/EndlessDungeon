import re
c = open('repo/assets/js/constant.min.js', encoding='utf-8').read()
i = c.find('"Laura"')
print('Laura ctx:', repr(c[max(0,i-260):i+120]))
