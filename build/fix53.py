p = 'repo/index.html'
h = open(p, encoding='utf-8').read()

# 1) 先去掉文件选择框后面那个提前闭合的 </div>
old1 = '<input id="import-file-input" type="file" accept=".txt,.json,.sav,.kid,text/plain" style="display:none"></label></div>'
new1 = '<input id="import-file-input" type="file" accept=".txt,.json,.sav,.kid,text/plain" style="display:none"></label>'
c1 = h.count(old1)
if c1: h = h.replace(old1, new1)
print('open close removed', c1)

# 2) 在导入按钮后闭合
old2 = '<button id="import-data-button" class="dpc-button" for="export-data" style="width:auto">导入数据</button>'
new2 = old2 + '</div>'
c2 = h.count(old2)
if c2: h = h.replace(old2, new2, 1)
print('close moved', c2)


old3 = '<div class="d-flex flex-wrap paste-wrap" style="gap:6px;margin-bottom:6px">'
new3 = '<div class="d-flex flex-wrap paste-wrap align-items-center" style="gap:6px;margin-bottom:6px">'
h = h.replace(old3, new3)
old4 = '<div class="d-flex flex-wrap" style="gap:6px;margin-bottom:6px">'
new4 = '<div class="d-flex flex-wrap align-items-center" style="gap:6px;margin-bottom:6px">'
h = h.replace(old4, new4)
open(p, 'w', encoding='utf-8', newline='').write(h)

