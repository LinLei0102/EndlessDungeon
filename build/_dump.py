import json, sys
start = int(sys.argv[1]); end = int(sys.argv[2]); width = int(sys.argv[3])
d = json.load(open('work/chunk_4.json', encoding='utf-8'))
for i, x in enumerate(d[start:end], start=start):
    c = x['ctx'].replace('\n', '<NL>')
    if len(c) > width:
        c = c[:width] + '...'
    print(str(i) + ' | ' + x['en'] + ' ||| ' + c)
