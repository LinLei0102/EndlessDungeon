# -*- coding: utf-8 -*-
import re, json

OV = {
 # 劳动名（三字母池）
 "Ade":"阿德","Bri":"布里","Cut":"卡特","Dea":"迪娅","Edo":"埃多","Flo":"弗洛","Gea":"吉娅",
 "Han":"汉","Ida":"艾达","Jae":"杰","Kim":"金","Lim":"林","Mia":"米娅","Neo":"尼奥","Oma":"奥玛",
 "Pia":"皮娅","Qaf":"卡夫","Rio":"里奥","Sam":"萨姆","Teo":"特奥","Uci":"乌奇","Vie":"薇",
 "Wan":"万","Xai":"赛","Yos":"约斯","Zea":"泽娅",
 # 常见名
 "Arthur":"亚瑟","Asher":"阿舍","Arlo":"阿尔洛","Isabel":"伊莎贝尔","Charles":"查尔斯",
 "Miguel":"米格尔","Roger":"罗杰","Kaleb":"凯莱布","Ruby":"鲁比","Liv":"丽芙","Edwin":"埃德温",
 "Scarlett":"斯嘉丽","Brennan":"布伦南","Olsen":"奥尔森","Erni":"埃尔尼","Wulan":"乌兰",
 "Qaila":"凯拉","Christo":"克里斯托","Brianna":"布里安娜","Dimitrious":"迪米特里奥斯",
 "Jayleen":"杰琳","Blaire":"布莱尔","Bernardine":"伯纳丁","Qorianka":"科里安卡","Anggun":"安贡",
 "Alexander":"亚历山大","Alexandra":"亚历山德拉","Adrian":"阿德里安","Adriana":"阿德里亚娜",
 "Amelia":"阿梅莉亚","Alyssa":"阿莉莎","Aisha":"艾莎","Abigail":"阿比盖尔","Alfonso":"阿方索",
 "Anderson":"安德森","Andres":"安德烈斯","Andre":"安德烈","Aldo":"阿尔多","Allen":"艾伦",
 "Alonzo":"阿隆索","Ali":"阿里","Amos":"阿莫斯","Anakin":"阿纳金","Anaya":"阿纳娅",
 "Anne":"安妮","Afgan":"阿夫甘","Aden":"阿登","Alya":"阿莉娅","Andi":"安迪","Amaya":"阿玛娅",
 "Amaria":"阿玛丽娅","Anais":"阿奈斯","Alaia":"阿莱娅","Alani":"阿拉尼","Alessia":"阿莱西娅",
 "Alianna":"阿莉安娜","Alivia":"阿莉维娅","Adalee":"阿黛莉","Adamaris":"阿达玛丽斯",
 "Adelynn":"阿黛琳","Ainhoa":"艾诺娅","Laura":"劳拉","Luca":"卢卡","Katy":"凯蒂","Diane":"黛安",
 "Oscar":"奥斯卡","Mogly":"莫格利","Brian":"布莱恩","Earl":"厄尔","Case":"凯斯","Nue":"努埃",
}

P = {
 "a":"阿","e":"埃","i":"伊","o":"奥","u":"乌","y":"伊",
 "ba":"巴","be":"贝","bi":"比","bo":"博","bu":"布",
 "ca":"卡","ce":"塞","ci":"西","co":"科","cu":"库","cy":"西",
 "da":"达","de":"德","di":"迪","do":"多","du":"杜","dy":"迪",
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
 "ta":"塔","te":"特","ti":"蒂","to":"托","tu":"图","ty":"蒂",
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
 "ny":"尼","ly":"利","ry":"里","my":"米","py":"皮","by":"比","vy":"维","sy":"西","gy":"吉","ky":"基","wy":"维","fy":"菲",
 "ck":"克","ph":"弗","th":"斯","sh":"什","ch":"奇","gh":"","wh":"沃",
 "ng":"恩","nk":"恩克","nd":"恩德","nt":"恩特","ns":"恩斯","nc":"恩克","mb":"姆","mp":"姆普",
 "st":"斯特","sk":"斯克","sp":"斯普","lt":"尔特","ld":"尔德","lk":"尔克","lm":"尔姆","lp":"尔普",
 "rt":"尔特","rd":"尔德","rk":"尔克","rl":"尔","rn":"恩","rm":"姆","rs":"尔斯","rg":"尔格",
}
C = {"b":"布","c":"克","d":"德","f":"弗","g":"格","h":"赫","j":"杰","k":"克","l":"尔",
     "m":"姆","n":"恩","p":"普","q":"克","r":"尔","s":"斯","t":"特","v":"维","w":"沃",
     "x":"克斯","z":"兹"}

def translit(name):
    if name in OV: return OV[name]
    s = name.lower().replace("'", "").replace("-", "").replace(" ", "")
    s = re.sub(r"(.)\1+", r"\1", s)
    if len(s) > 2 and s.endswith("e") and s[-2] not in "aeiou":
        s = s[:-1]
    out, i = [], 0
    while i < len(s):
        hit = False
        for L in (4, 3, 2):
            frag = s[i:i+L]
            if len(frag) == L and frag in P:
                out.append(P[frag]); i += L; hit = True; break
        if hit: continue
        ch = s[i]
        if ch in P: out.append(P[ch])
        elif ch in C: out.append(C[ch])
        i += 1
    return "".join(out) or name

try:
    OV.update(json.load(open('work/name_ov_extra.json', encoding='utf-8')))
except Exception:
    pass
groups = json.load(open('work/name_groups.json', encoding='utf-8'))
allnames = sorted({n for v in groups.values() for n in v if re.fullmatch(r"[A-Za-z][A-Za-z' -]*", n)})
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
for n in ["Ade","Cut","Brian","Arthur","Asher","Arlo","Isabel","Charles","Laura","Katy"]:
    print(n, '->', m.get(n, '(not in pool)'))
