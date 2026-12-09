import re, html, collections
h = open('repo/index.html', encoding='utf-8').read()
h = re.sub(r'<script[\s\S]*?</script>|<style[\s\S]*?</style>', '', h)
texts = re.findall(r'>([^<>]+)<', h)
seen = collections.Counter()
for t in texts:
    s = html.unescape(t).strip()
    if not re.search(r'[A-Za-z]{3,}', s): continue
    if re.search(r'[A-Za-z]{3,}\s+[A-Za-z]{3,}', s) or re.search(r'[\u4e00-\u9fff]', s):
        seen[s] += 1
print('remaining english-ish nodes:', len(seen))
for k, v in seen.most_common(25): print(v, '|', k[:120])
