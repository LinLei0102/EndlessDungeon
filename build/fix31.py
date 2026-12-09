import os
root_index = '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<title>库洛挂机地牢 · 汉化版</title>
<meta http-equiv="refresh" content="0; url=repo/index.html">
<style>body{background:#222;color:#eee;font-family:system-ui,sans-serif;display:flex;align-items:center;justify-content:center;height:100vh;margin:0}a{color:#7ea6ff}</style>
</head>
<body>
<div>正在进入汉化版… 如果没有自动跳转，请点 <a href="repo/index.html">这里</a>。</div>
</body>
</html>
'''
open('index.html', 'w', encoding='utf-8', newline='').write(root_index)
print('root index created')

p = 'repo/index.html'
h = open(p, encoding='utf-8').read()
tag = '<span id="zh-build-tag" style="margin-left:8px;opacity:.85">汉化版</span>'
if 'zh-build-tag' not in h:
    anchor = '<span id="version"></span>'
    if anchor in h:
        h = h.replace(anchor, anchor + tag, 1)
        open(p, 'w', encoding='utf-8', newline='').write(h)
        print('build tag added')
    else:
        print('version anchor not found')
