import re
# ---------- HTML ----------
hp = 'repo/index.html'
h = open(hp, encoding='utf-8').read()

copy_btn = '<button id="copy-data-button" class="dpc-button">复制到剪贴板</button>'
anchor1 = '<button id="download-data-button" class="dpc-button">下载数据</button>'
if 'copy-data-button' not in h and anchor1 in h:
    h = h.replace(anchor1, anchor1 + ' ' + copy_btn, 1)
    print('copy button added')

paste_btn = ('<button id="paste-data-button" class="dpc-button">从剪贴板粘贴</button> '
             '<label class="dpc-button" style="display:inline-block;margin:0;cursor:pointer">选择文件导入'
             '<input id="import-file-input" type="file" accept=".txt,.json,.sav,.kid,text/plain" style="display:none"></label> ')
anchor2 = '<button id="import-data-button" class="dpc-button" for="export-data">导入数据</button>'
if 'paste-data-button' not in h and anchor2 in h:
    h = h.replace(anchor2, paste_btn + anchor2, 1)
    print('paste + file input added')

entry = ('<div class="col-xl-12 col-lg-12 col-md-6 col-sm-12 col-12 row"><div class="col-xl-12 col-lg-12 col-md-12 col-sm-12 my-2">'
         '<button id="open-save-manager-button" class="dpc-button w-auto">存档管理（导出 / 导入）</button>'
         '</div></div>')
anchor3 = '<div id="setting-save-timer"'
if 'open-save-manager-button' not in h and anchor3 in h:
    h = h.replace(anchor3, entry + anchor3, 1)
    print('settings entry added')

open(hp, 'w', encoding='utf-8', newline='').write(h)

# ---------- JS ----------
jp = 'repo/assets/js/game.min.js'
s = open(jp, encoding='utf-8').read()

gate = 'if(setting.devPage){ componentAction ("export-import", "removeClass", "d-none"); }'
if gate in s:
    s = s.replace(gate, 'componentAction ("export-import", "removeClass", "d-none");')
    print('sidebar always visible')

hooks = '''
window.__zhToast=function(msg){ $("#modalNotification").modal("show"); componentAction("notification-text","replaceText",msg); };
$("#open-save-manager-button").on("click", function(){ hideAllContent(); showExportImportArea(); });
$("#copy-data-button").on("click", function(){
  if(!$("#export-data").val()) exportData();
  var txt = $("#export-data").val() || "";
  if(!txt){ window.__zhToast("请先点击「导出数据」生成存档文本"); return; }
  var ok=function(){ window.__zhToast("已复制到剪贴板"); };
  var fb=function(){ var el=$("#export-data")[0]; el.focus(); el.select(); try{ document.execCommand("copy"); ok(); }catch(e){ window.__zhToast("复制失败，请手动全选复制"); } };
  if(navigator.clipboard && navigator.clipboard.writeText){ navigator.clipboard.writeText(txt).then(ok).catch(fb); } else fb();
});
$("#paste-data-button").on("click", function(){
  var apply=function(t){ t=(t||"").trim(); if(!t){ window.__zhToast("剪贴板里没有文本"); return; } $("#import-data").val(t); $("#modalImportDataForm").modal("show"); };
  if(navigator.clipboard && navigator.clipboard.readText){ navigator.clipboard.readText().then(apply).catch(function(){ window.__zhToast("无法读取剪贴板，请手动粘贴到输入框"); }); }
  else window.__zhToast("当前浏览器不支持读取剪贴板，请手动粘贴");
});
$("#import-file-input").on("change", function(e){
  var f=e.target.files && e.target.files[0]; if(!f) return;
  var r=new FileReader();
  r.onload=function(){ var t=String(r.result||"").trim(); if(!t){ window.__zhToast("文件为空"); return; } $("#import-data").val(t); $("#modalImportDataForm").modal("show"); };
  r.readAsText(f);
  $(this).val("");
});
'''
if '__zhToast' not in s:
    anchor = '})(jQuery);'
    i = s.rfind(anchor)
    s = s[:i] + hooks + s[i:]
    print('handlers injected')
open(jp, 'w', encoding='utf-8', newline='').write(s)


# ---------- nav visible ----------
h = open(hp, encoding='utf-8').read()
_nav_old = '<li id="export-import" class="nav-item cursor-button d-none">'
_nav_new = '<li id="export-import" class="nav-item cursor-button">'
if _nav_old in h:
    h = h.replace(_nav_old, _nav_new)
    open(hp, 'w', encoding='utf-8', newline='').write(h)
    print('nav visible')


h = open(hp, encoding='utf-8').read()
wrap = '<div class="d-flex flex-wrap" style="gap:6px;margin-bottom:6px">'
r1 = '<button id="export-data-button" class="dpc-button">\u5bfc\u51fa\u6570\u636e</button>'
if r1 in h and wrap not in h:
    h = h.replace(r1, wrap + '<button id="export-data-button" class="dpc-button w-auto">\u5bfc\u51fa\u6570\u636e</button>', 1)
    h = h.replace('<button id="copy-data-button" class="dpc-button">\u590d\u5236\u5230\u526a\u8d34\u677f</button>', '<button id="copy-data-button" class="dpc-button w-auto">\u590d\u5236\u5230\u526a\u8d34\u677f</button></div>', 1)
    h = h.replace('<button id="download-data-button" class="dpc-button">\u4e0b\u8f7d\u6570\u636e</button>', '<button id="download-data-button" class="dpc-button w-auto">\u4e0b\u8f7d\u6570\u636e</button>', 1)
    print('export row wrapped')
r2 = '<button id="paste-data-button" class="dpc-button">\u4ece\u526a\u8d34\u677f\u7c98\u8d34</button>'
if r2 in h and 'paste-wrap' not in h:
    h = h.replace(r2, wrap.replace('d-flex flex-wrap', 'd-flex flex-wrap paste-wrap') + r2, 1)
    h = h.replace('<input id="import-file-input" type="file" accept=".txt,.json,.sav,.kid,text/plain" style="display:none"></label>', '<input id="import-file-input" type="file" accept=".txt,.json,.sav,.kid,text/plain" style="display:none"></label></div>', 1)
    h = h.replace('<button id="import-data-button" class="dpc-button" for="export-data">', '<button id="import-data-button" class="dpc-button w-auto" for="export-data">', 1)
    print('import row wrapped')
open(hp, 'w', encoding='utf-8', newline='').write(h)

h = open(hp, encoding='utf-8').read()
h = h.replace('<button id="paste-data-button" class="dpc-button">', '<button id="paste-data-button" class="dpc-button" style="width:auto;flex:0 0 auto">')
h = h.replace('<label class="dpc-button" style="display:inline-block;margin:0;cursor:pointer">', '<label class="dpc-button" style="display:inline-block;margin:0;cursor:pointer;width:auto;flex:0 0 auto">')
h = h.replace('<button id="import-data-button" class="dpc-button w-auto" for="export-data">', '<button id="import-data-button" class="dpc-button" for="export-data">')
open(hp, 'w', encoding='utf-8', newline='').write(h)

h = open(hp, encoding='utf-8').read()
h = h.replace('<button id="import-data-button" class="dpc-button" for="export-data">', '<button id="import-data-button" class="dpc-button" for="export-data" style="width:auto">')
open(hp, 'w', encoding='utf-8', newline='').write(h)