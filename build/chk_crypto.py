s = open('repo/assets/js/crypto-js.min.js', encoding='utf-8', errors='replace').read()
print('len', len(s))
print('head:', s[:180].replace('\n',' '))
print('tail:', s[-180:].replace('\n',' '))
print('has AES:', 'AES' in s)
o = open('repo/orig/crypto-js.min.js', encoding='utf-8', errors='replace').read() if __import__('os').path.exists('repo/orig/crypto-js.min.js') else None
print('orig exists:', o is not None, 'same:', (o == s) if o else 'n/a')
