import re
h = open('repo/index.html', encoding='utf-8').read()
i = h.find('id="export-import-div"')
j = h.find('id="export-import-div"', i+10)
print(h[i:i+2600])
