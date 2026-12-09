import re
s = open('repo/assets/js/game.min.js', encoding='utf-8').read()
m = re.search(r'var __zhLabelMap=(\{.*?\});', s, re.S)
if m:
    import json
    d = json.loads(m.group(1))
    for k in ['Billionaire','Dpc-coin','Dps-coin','Labor','World','Tower','Item','Pet','Steal','Sec']:
        print(k, '->', d.get(k))
    print('total keys', len(d))
