import json, re, glob
D = {}
for f in sorted(glob.glob('work/zh/chunk_*.json')) + ['work/manual.json','work/manual2.json','work/manual3.json','work/manual4.json']:
    try: D.update(json.load(open(f, encoding='utf-8')))
    except Exception: pass
def slug(s, sep='-'):
    s = s.strip().lower(); s = re.sub(r'\s+', sep, s); s = re.sub(r'[^a-z0-9\-]', '', s); return s
names = set()
for f in ['repo/orig/constant.min.js', 'repo/orig/game.min.js']:
    s = open(f, encoding='utf-8').read()
    for pat in (r'name:\s*"([^"]{1,40})"', r'type:\s*"([^"]{1,40})"', r'material:\s*"([^"]{1,40})"', r'unit:\s*"([^"]{1,40})"', r'feature:\s*"([^"]{1,40})"'):
        names.update(re.findall(pat, s))
m = {}
for n in names:
    if n in D:
        zh = D[n]
        if re.search(r'[\u4e00-\u9fff]', zh): m[zh] = slug(n)
extra = {
 '财富之塔':'tower-of-wealth','荣耀之塔':'tower-of-glory','灵力之塔':'tower-of-spirit','力量之塔':'tower-of-force',
 '装备之塔':'tower-of-equipment','灵魂之塔':'tower-of-soul','闪耀之塔':'tower-of-sparkling','财宝之塔':'tower-of-treasure',
 '金币袋':'pouch-of-coin','灵珠袋':'pouch-of-orbs','灵石':'spirit-stone','装备部件':'gear','精英碎片':'elite-fragment',
 '图纸':'blueprint','高塔钥匙':'key','代币':'token','四叶草':'clover','灵珠':'orbs','灵魂':'soul','金币':'coin',
 '装备':'equipment','票券':'ticket','优惠券':'coupon',
 '小时':'hours','天':'days','分钟':'minutes','秒':'seconds','月':'months','年':'years','永久':'permanent',
 '件':'pcs','次':'times','级':'level','层':'floor','个':'pcs','个任务':'tasks','经验':'exp',
 '战斗中':'battling','休息中':'resting','训练中':'training','已阵亡':'died','死亡':'died','工作中':'working','待机':'idle','全天':'all-day','进行中':'on-progress',
}
for k, v in extra.items(): m.setdefault(k, v)
json.dump(m, open('work/imgmap.json','w',encoding='utf-8'), ensure_ascii=False, indent=0)
print('imgmap', len(m))
