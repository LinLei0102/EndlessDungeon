import json
keep = ["Dowager Faustina","Herald Gajah-Mada","King #username","King Kuro","KingdomName","Queen #username","Queen Faustina","Treasure Hunter","narator","treasure hunter",
        "Cut","Flo","Gea","Dinar","Brahma","Hortensia","Temperance","Earl","Uber","Novice","Newbie","Beginner"]
json.dump(keep, open('work/protect.json','w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('protect', len(keep))
