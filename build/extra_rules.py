# -*- coding: utf-8 -*-
import re, json, os

BASE = os.path.dirname(os.path.abspath('work/translit2.py'))
src = open('work/translit2.py', encoding='utf-8').read()

# 追加规则
extra_pairs = {
 "lau":"劳","mau":"毛","pau":"保","tau":"陶","sau":"绍",
 "ty":"蒂","dy":"迪","ny":"尼","ly":"利","ry":"里","my":"米","py":"皮","by":"比","vy":"维","sy":"西","gy":"吉","ky":"基","wy":"维","fy":"菲",
 "ea":"伊","oa":"奥","ue":"尤",
}
print(json.dumps(extra_pairs, ensure_ascii=False))
