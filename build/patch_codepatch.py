import re
p = 'work/codepatch.py'
s = open(p, encoding='utf-8').read()
old = 'if(!m)return;var zh=m[2];if(__zhImgMap[zh]){t.src=m[1]+__zhImgMap[zh]+"."+m[3];}},true);'
new = ('var st=t.getAttribute("data-zhfb");if(st==="ph")return;'
       'if(!m)return;var zh=m[2];'
       'if(st!=="map"&&__zhImgMap[zh]){t.setAttribute("data-zhfb","map");t.src=m[1]+__zhImgMap[zh]+"."+m[3];return;}'
       't.setAttribute("data-zhfb","ph");t.src="assets/images/material-placeholder.svg";},true);')
print('found', s.count(old))
s = s.replace(old, new)
open(p, 'w', encoding='utf-8', newline='').write(s)