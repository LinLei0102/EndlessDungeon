p = 'work/fix27.py'
s = open(p, encoding='utf-8').read()
s = s.replace('"componentAction (\\"import-data\\", \\"clearArea\\", \\"\\"); $(\\"#notification-ok-button\\").val(true); "\n"}"',
              '"componentAction (\\"import-data\\", \\"clearArea\\", \\"\\"); $(\\"#notification-ok-button\\").val(true); "\n"};"')
open(p, 'w', encoding='utf-8').write(s)
print('patched fix27:', s.count('\\n"};"'))
