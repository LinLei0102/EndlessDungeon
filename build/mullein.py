import re, os
c = open('repo/assets/js/constant.min.js', encoding='utf-8').read()
i = c.find('毛蕊花')
print('ENTRY:', repr(c[max(0,i-260):i+120]))
imgs = sorted(os.listdir('repo/assets/images'))
cands = [f for f in imgs if any(k in f for k in ('mull','verb','flower','bloom','leaf'))]
print('candidates:', cands[:20])
print('total images', len(imgs))
