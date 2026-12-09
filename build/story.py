import re
c = open('repo/orig/constant.min.js', encoding='utf-8').read()
i = c.find('type: "prolog"')
while i > 0 and i < len(c):
    print(repr(c[max(0,i-500):i+300]))
    break
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
k = j.find('nextStory')
print('=== render fn ===')
m = re.search(r'var (showFirstTimeStory|nextStory|storyAnimation)\s*=', j)
if m:
    print(j[m.start():m.start()+1200])
