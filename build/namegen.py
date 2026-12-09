# -*- coding: utf-8 -*-
import re, json

OVERRIDE = {
 "Alexander":"亚历山大","Alexandra":"亚历山德拉","Adrian":"阿德里安","Adriana":"阿德里亚娜",
 "Amelia":"阿梅莉亚","Alyssa":"阿莉莎","Aisha":"艾莎","Abigail":"阿比盖尔","Alfonso":"阿方索",
 "Anderson":"安德森","Andres":"安德烈斯","Andre":"安德烈","Aldo":"阿尔多","Allen":"艾伦",
 "Alonzo":"阿隆索","Ali":"阿里","Amos":"阿莫斯","Anakin":"阿纳金","Anaya":"阿纳娅",
 "Anne":"安妮","Afgan":"阿夫甘","Ade":"阿德","Aden":"阿登","Alya":"阿莉娅",
 "Andi":"安迪","Amaya":"阿玛娅","Amaria":"阿玛丽娅","Anais":"阿奈斯","Alaia":"阿莱娅",
 "Alani":"阿拉尼","Alessia":"阿莱西娅","Alianna":"阿莉安娜","Alivia":"阿莉维娅","Adalee":"阿黛莉",
 "Adamaris":"阿达玛丽斯","Adelynn":"阿黛琳","Ainhoa":"艾诺娅","Laura":"劳拉","Luca":"卢卡",
 "Katy":"凯蒂","Diane":"黛安","Oscar":"奥斯卡","Mogly":"莫格利","Brian":"布莱恩",
 "Westerling":"韦斯特林","Senopati":"塞诺帕蒂","Aztex":"阿兹特克","Bhayangkara":"巴扬卡拉",
}

PAIRS = {
 "a":"阿","e":"埃","i":"伊","o":"奥","u":"乌","y":"伊",
 "ba":"巴","be":"贝","bi":"比","bo":"博","bu":"布",
 "ca":"卡","ce":"塞","ci":"西","co":"科","cu":"库",
 "da":"达","de":"德","di":"迪","do":"多","du":"杜",
 "fa":"法","fe":"费","fi":"菲","fo":"福","fu":"弗",
 "ga":"加","ge":"格","gi":"吉","go":"戈","gu":"古",
 "ha":"哈","he":"赫","hi":"希","ho":"霍","hu":"胡",
 "ja":"贾","je":"杰","ji":"吉","jo":"乔","ju":"朱",
 "ka":"卡","ke":"凯","ki":"基","ko":"科","ku":"库",
 "la":"拉","le":"莱","li":"利","lo":"洛","lu":"卢",
 "ma":"马","me":"梅","mi":"米","mo":"莫","mu":"穆",
 "na":"纳","ne":"内","ni":"尼","no":"诺","nu":"努",
 "pa":"帕","pe":"佩","pi":"皮","po":"波","pu":"普",
 "qa":"卡","qe":"凯","qi":"奇","qo":"科","qu":"库",
 "ra":"拉","re":"雷","ri":"里","ro":"罗","ru":"鲁",
 "sa":"萨","se":"塞","si":"西","so":"索","su":"苏",
 "ta":"塔","te":"特","ti":"蒂","to":"托","tu":"图",
 "va":"瓦","ve":"韦","vi":"维","vo":"沃","vu":"武",
 "wa":"瓦","we":"韦","wi":"维","wo":"沃","wu":"伍",
 "xa":"扎","xe":"泽","xi":"齐","xo":"佐","xu":"祖",
 "ya":"亚","ye":"耶","yi":"伊","yo":"约","yu":"尤",
 "za":"扎","ze":"泽","zi":"齐","zo":"佐","zu":"祖",
 "ai":"艾","ay":"艾","ey":"伊","oi":"奥","oy":"奥","ou":"欧","oo":"乌","ee":"伊","ea":"伊",
 "au":"奥","oa":"奥","ie":"伊","ia":"娅","io":"约","ua":"瓦","ue":"尤","ui":"维","uo":"沃",
 "lau":"劳","mau":"毛","pau":"保","tau":"陶","sau":"绍",
 "an":"安","en":"恩","in":"因","on":"昂","un":"温",
 "ar":"尔","er":"尔","ir":"尔","or":"奥","ur":"尔",
 "al":"尔","el":"尔","il":"尔","ol":"尔","ul":"尔",
 "us":"斯","is":"斯","es":"斯","as":"斯","os":"斯",
 "ty":"蒂","dy":"迪","ny":"尼","ly":"利","ry":"里","my":"米","py":"皮","by":"比","vy":"维","sy":"西","gy":"吉","ky":"基","wy":"维","fy":"菲",
 "ck":"克","ph":"弗","th":"斯","sh":"什","ch":"奇","gh":"","wh":"沃",
 "ng":"恩","nk":"恩克","nd":"恩德","nt":"恩特","ns":"恩斯","nc":"恩克","mb":"姆","mp":"姆普",
 "st":"斯特","sk":"斯克","sp":"斯普","lt":"尔特","ld":"尔德","lk":"尔克","lm":"尔姆","lp":"尔普",
 "rt":"尔特","rd":"尔德","rk":"尔克","rl":"尔","rn":"恩","rm":"姆","rs":"尔斯","rg":"尔格",
}
CONS = {"b":"布","c":"克","d":"德","f":"弗","g":"格","h":"赫","j":"杰","k":"克","l":"尔",
        "m":"姆","n":"恩","p":"普","q":"克","r":"尔","s":"斯","t":"特","v":"维","w":"沃",
        "x":"克斯","z":"兹"}

def translit(name):
    if name in OVERRIDE: return OVERRIDE[name]
    s = name.lower().replace("'", "").replace("-", "").replace(" ", "")
    s = re.sub(r"(.)\1+", r"\1", s)
    if len(s) > 2 and s.endswith("e") and s[-2] not in "aeiou":
        s = s[:-1]
    out, i = [], 0
    while i < len(s):
        hit = False
        for L in (4, 3, 2):
            frag = s[i:i+L]
            if len(frag) == L and frag in PAIRS:
                out.append(PAIRS[frag]); i += L; hit = True; break
        if hit: continue
        ch = s[i]
        if ch in PAIRS: out.append(PAIRS[ch]); i += 1
        elif ch in CONS: out.append(CONS[ch]); i += 1
        else: i += 1
    res = "".join(out)
    return res if res else name

c = open('repo/assets/js/constant.min.js', encoding='utf-8').read()
spans = []
for key, span in (('masterLabor', 3600), ('masterDwellers', 6000), ('masterArmy', 4200)):
    i = c.find(key)
    names = re.findall(r'"([A-Za-z][A-Za-z\' -]*)"', c[i:i+span])
    spans.append((key, names))

allnames = sorted({n for _, ns in spans for n in ns})
m, used = {}, {}
for n in allnames:
    zh = translit(n)
    if zh in used:
        used[zh] += 1
        zh = zh + ["", "尔", "娜", "斯"][min(used[zh], 3)]
    else:
        used[zh] = 0
    m[n] = zh

json.dump(m, open('work/name_zh.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('names', len(m))
for n in ["Ade","Bri","Cut","Brian","Laura","Katy","Diane","Oscar","Gandalf","Senopati","Westerling","Aztex"]:
    print(n, '->', m.get(n))
