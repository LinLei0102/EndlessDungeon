import json, re
r = json.load(open('work/report.json', encoding='utf-8'))
WHITE = set('DPC DPS HP Exp Lv VIP UTC ID SSS Pc Pcs Sec Min Max OK Discord Kuro Idle Dungeon Kuropone Zykooo Potatomaster'.split())
for mid, d in r['menus'].items():
    lines = [l.strip() for l in d['full'].split('\n') if l.strip()]
    bad = []
    for l in lines:
        if re.search(r'[A-Za-z]{2,}', l) and re.search(r'[A-Za-z]{2,}\s+[A-Za-z]{2,}', l):
            if l.startswith('v 0'): continue
            bad.append(l)
    if bad:
        print('###', mid, len(bad))
        for b in bad[:6]: print('   ', b[:110])
