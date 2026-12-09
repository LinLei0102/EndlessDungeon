import json, re, sys, os, shutil, glob, subprocess

REPO = 'repo'
ORIG = 'repo/orig'

def ensure_orig():
    os.makedirs(ORIG, exist_ok=True)
    for rel, name in [('index.html','index.html'), ('assets/js/game.min.js','game.min.js'), ('assets/js/constant.min.js','constant.min.js')]:
        dst = os.path.join(ORIG, name)
        if not os.path.exists(dst):
            shutil.copyfile(os.path.join(REPO, rel), dst); print('backup', rel)

ANCHOR = '<div id="global-setting-div" class="row col-xl-12 col-lg-12 col-md-12 col-sm-12 col-12 p-0 hero-area left-align pb-2 pre-scrollable">'

LANG_BLOCK = '''
<div id="lang-setting-div" class="col-xl-4 col-lg-4 col-md-6 col-sm-6 col-12 row">
<div class="col-xl-12 col-lg-12 col-md-12 col-sm-12 my-2 font-weight-bold font-underline">Language / 语言</div>
<div class="row col-xl-12 col-lg-12 col-md-12 col-sm-12">
<div class="col-xl-12 col-lg-12 col-md-12 col-sm-12 col-12 v-center-flex">
<label for="setting-lang-zh" class="cursor-button v-center-flex"><input type="radio" name="setting-lang" id="setting-lang-zh" value="zh">&nbsp;中文</label>
</div>
<div class="col-xl-12 col-lg-12 col-md-12 col-sm-12 col-12 v-center-flex">
<label for="setting-lang-en" class="cursor-button v-center-flex"><input type="radio" name="setting-lang" id="setting-lang-en" value="en">&nbsp;English</label>
</div>
</div>
</div>
'''.strip()

def inject(html):
    assert ANCHOR in html, 'anchor missing'
    html = html.replace(ANCHOR, ANCHOR + LANG_BLOCK, 1)
    assert '</body>' in html
    html = html.replace('</body>', '<script src="assets/js/lang-switch.js"></script></body>', 1)
    return html

def main():
    ensure_orig()
    parts = sorted(glob.glob('work/zh/chunk_*.json')) + ['work/manual.json', 'work/manual2.json', 'work/manual3.json', 'work/manual4.json', 'work/attrs_zh.json', 'work/long_zh.json', 'work/tips_zh.json', 'work/names_zh.json']
    subprocess.check_call([sys.executable, 'work/patch.py'] + parts)
    subprocess.check_call([sys.executable, 'work/codepatch.py'])
    subprocess.check_call([sys.executable, 'work/fix1.py'])
    subprocess.check_call([sys.executable, 'work/fix2.py'])
    subprocess.check_call([sys.executable, 'work/fix3.py'])
    subprocess.check_call([sys.executable, 'work/fix4.py'])
    subprocess.check_call([sys.executable, 'work/fix5.py'])
    subprocess.check_call([sys.executable, 'work/fix6.py'])
    subprocess.check_call([sys.executable, 'work/fix7.py'])
    subprocess.check_call([sys.executable, 'work/fix8.py'])
    subprocess.check_call([sys.executable, 'work/fix10.py'])
    subprocess.check_call([sys.executable, 'work/fix11.py'])
    subprocess.check_call([sys.executable, 'work/fix12.py'])
    subprocess.check_call([sys.executable, 'work/fix13.py'])
    subprocess.check_call([sys.executable, 'work/fix14.py'])
    subprocess.check_call([sys.executable, 'work/fix15.py'])
    subprocess.check_call([sys.executable, 'work/fix16.py'])
    subprocess.check_call([sys.executable, 'work/fix17.py'])
    subprocess.check_call([sys.executable, 'work/fix18.py'])
    subprocess.check_call([sys.executable, 'work/fix19.py'])
    subprocess.check_call([sys.executable, 'work/fix20.py'])
    subprocess.check_call([sys.executable, 'work/fix21.py'])
    subprocess.check_call([sys.executable, 'work/fix22.py'])
    subprocess.check_call([sys.executable, 'work/fix23.py'])
    subprocess.check_call([sys.executable, 'work/fix24.py'])
    subprocess.check_call([sys.executable, 'work/fix25.py'])
    subprocess.check_call([sys.executable, 'work/fix26.py'])
    subprocess.check_call([sys.executable, 'work/fix27.py'])
    subprocess.check_call([sys.executable, 'work/fix28.py'])
    subprocess.check_call([sys.executable, 'work/fix29.py'])
    subprocess.check_call([sys.executable, 'work/fix30.py'])
    subprocess.check_call([sys.executable, 'work/fix31.py'])
    subprocess.check_call([sys.executable, 'work/fix32.py'])
    subprocess.check_call([sys.executable, 'work/fix33.py'])
    subprocess.check_call([sys.executable, 'work/fix34.py'])
    subprocess.check_call([sys.executable, 'work/fix35.py'])
    subprocess.check_call([sys.executable, 'work/fix36.py'])
    subprocess.check_call([sys.executable, 'work/fix37.py'])
    subprocess.check_call([sys.executable, 'work/fix38.py'])
    subprocess.check_call([sys.executable, 'work/fix39.py'])
    subprocess.check_call([sys.executable, 'work/fix40.py'])
    subprocess.check_call([sys.executable, 'work/fix41.py'])
    subprocess.check_call([sys.executable, 'work/fix42.py'])
    subprocess.check_call([sys.executable, 'work/fix43.py'])
    subprocess.check_call([sys.executable, 'work/fix44.py'])
    subprocess.check_call([sys.executable, 'work/fix45.py'])
    subprocess.check_call([sys.executable, 'work/fix46.py'])
    subprocess.check_call([sys.executable, 'work/fix47.py'])
    subprocess.check_call([sys.executable, 'work/fix48.py'])
    subprocess.check_call([sys.executable, 'work/fix49.py'])
    subprocess.check_call([sys.executable, 'work/fix50.py'])
    subprocess.check_call([sys.executable, 'work/fix51.py'])
    subprocess.check_call([sys.executable, 'work/fix52.py'])
    subprocess.check_call([sys.executable, 'work/fix53.py'])
    subprocess.check_call([sys.executable, 'work/fix54.py'])
    subprocess.check_call([sys.executable, 'work/fix55.py'])
    subprocess.check_call([sys.executable, 'work/fix56.py'])
    en_html = open(os.path.join(ORIG,'index.html'), encoding='utf-8').read()
    en_html = en_html.replace('assets/js/game.min.js','assets/js/game.en.min.js').replace('assets/js/constant.min.js','assets/js/constant.en.min.js')
    open(os.path.join(REPO,'index.en.html'),'w',encoding='utf-8',newline='').write(inject(en_html))
    shutil.copyfile(os.path.join(ORIG,'game.min.js'), os.path.join(REPO,'assets/js/game.en.min.js'))
    shutil.copyfile(os.path.join(ORIG,'constant.min.js'), os.path.join(REPO,'assets/js/constant.en.min.js'))
    zh = open(os.path.join(REPO,'index.html'), encoding='utf-8').read()
    zh = inject(zh).replace('<html lang="en">','<html lang="zh-CN">',1)
    open(os.path.join(REPO,'index.html'),'w',encoding='utf-8',newline='').write(zh)
    subprocess.check_call([sys.executable, 'work/fix27b.py'])
    print('build done')

main()
