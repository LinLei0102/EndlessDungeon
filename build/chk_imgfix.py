import re
p = 'work/codepatch.py'
s = open(p, encoding='utf-8').read()
old_start = "    'document.addEventListener(\"error\""
print('has old handler:', old_start in s)
# 替换 IMGFIX 中的监听器体
old_body = ("'document.addEventListener(\"error\",function(e){var t=e.target;if(!t||t.tagName!==\"IMG\")return;'\n"
            "    'var src=t.getAttribute(\"src\")||\"\";var m=src.match(/^(assets\\\\/images\\\\/)(.+)\\\\.(svg|png|webp|jpg|gif)$/);'\n"
            "    'if(!m)return;var zh=m[2];if(__zhImgMap[zh]){t.src=m[1]+__zhImgMap[zh]+\".\"+m[3];}},true);')")
print('old body matched:', old_body in s)
