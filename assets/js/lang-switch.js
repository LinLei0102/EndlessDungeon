(function () {
  var KEY = 'kid_lang';
  function radios() { return document.querySelectorAll('input[name="setting-lang"]'); }
  function setRadio(v) {
    var list = radios();
    for (var i = 0; i < list.length; i++) list[i].checked = (list[i].value === v);
  }
  function go(v) {
    try { if (window.__kidSave) window.__kidSave(); } catch (e) {}
    try { localStorage.setItem(KEY, v); } catch (e) {}
    var target = (v === 'en') ? 'index.en.html' : 'index.html';
    setTimeout(function () { window.location.href = target; }, 300);
  }
  function bind() {
    var cur = 'zh';
    try { cur = localStorage.getItem(KEY) || 'zh'; } catch (e) {}
    setRadio(cur);
    var list = radios();
    for (var i = 0; i < list.length; i++) {
      list[i].addEventListener('change', function () { go(this.value); });
    }
  }
  // 中文字体与排版微调：侧栏品牌不换行、中文用系统字体
  var css = '.sidebar-brand-icon{font-size:0.95rem;line-height:1.15;white-space:nowrap;letter-spacing:0}' +
            'body,button,input,select,textarea,.dpc-button{font-family:"Microsoft YaHei","PingFang SC","Noto Sans SC","Hiragino Sans GB",system-ui,sans-serif}' +
            '.white-space{white-space:pre-wrap}';
  var st = document.createElement('style');
  st.type = 'text/css';
  st.appendChild(document.createTextNode(css));
  (document.head || document.documentElement).appendChild(st);
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', bind);
  else bind();
})();
