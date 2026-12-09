# -*- coding: utf-8 -*-
import re

# 常见人名优先（手工）
OVERRIDE = {
 "Alexander":"亚历山大","Alexandra":"亚历山德拉","Adrian":"阿德里安","Adriana":"阿德里亚娜",
 "Amelia":"阿梅莉亚","Alyssa":"阿莉莎","Aisha":"艾莎","Abigail":"阿比盖尔","Alfonso":"阿方索",
 "Anderson":"安德森","Andres":"安德烈斯","Andre":"安德烈","Aldo":"阿尔多","Allen":"艾伦",
 "Alonzo":"阿隆佐","Ali":"阿里","Amos":"阿莫斯","Anakin":"阿纳金","Anaya":"阿纳娅",
 "Anggun":"安贡","Anne":"安妮","Afgan":"阿夫甘","Ade":"阿德","Aden":"阿登","Alya":"阿莉娅",
 "Andi":"安迪","Amaya":"阿玛娅","Amaria":"阿玛丽娅","Anais":"阿奈斯","Alaia":"阿莱娅",
 "Alani":"阿拉尼","Alessia":"阿莱西娅","Alianna":"阿莉安娜","Alivia":"阿莉维娅","Adalee":"阿黛莉",
 "Adamaris":"阿达玛丽斯","Adelynn":"阿黛琳","Ainhoa":"艾诺娅",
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
 # 复合元音
 "ai":"艾","ay":"艾","ey":"伊","oi":"奥","oy":"奥","ou":"欧","oo":"乌","ee":"伊","ea":"伊",
 "au":"奥","oa":"奥","ie":"伊","ia":"娅","io":"约","ua":"瓦","ue":"韦","ui":"维","uo":"沃",
 # 常见尾缀
 "an":"安","en":"恩","in":"因","on":"昂","un":"温",
 "ar":"尔","er":"尔","ir":"尔","or":"奥","ur":"尔",
 "al":"尔","el":"尔","il":"尔","ol":"尔","ul":"尔",
 "us":"斯","is":"斯","es":"斯","as":"斯","os":"斯",
 "ck":"克","ph":"弗","th":"斯","sh":"什","ch":"奇","gh":"","wh":"沃","qu":"库",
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
    s = re.sub(r"(.)\1+", r"\1", s)   # 叠字母合一
    out, i = [], 0
    while i < len(s):
        for L in (4, 3, 2, 1):
            frag = s[i:i+L]
            if len(frag) == L and frag in PAIRS:
                out.append(PAIRS[frag]); i += L; break
            if L == 1 and frag in CONS:
                out.append(CONS[frag]); i += 1; break
        else:
            i += 1
    res = "".join(out)
    return res or name

tests = ["Ade","Bri","Cut","Dea","Edo","Flo","Gea","Han","Ida","Jae","Kim","Lim","Mia","Neo","Oma","Pia","Qaf","Rio","Sam","Teo","Uci","Vie","Wan","Xai","Yos","Zea","Brian","Laura","Oscar","Mogly","Earl","Gandalf","Persephone","Katy","Yongki","Diane","Luca","Tasya","Rully","Senopati","Westerling","Aztex","Bhayangkara"]
for n in tests:
    print(n, '->', translit(n))
