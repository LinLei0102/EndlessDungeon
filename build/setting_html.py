import re
h = open('repo/index.html', encoding='utf-8').read()
for key in ['全局设置', 'cloud-save-tab-link', 'local-save-slider', 'setting-save-timer']:
    i = h.find(key)
    print('==', key, i)
    if i > 0: print(repr(h[max(0,i-320):i+320]))
