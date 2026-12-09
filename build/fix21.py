import re
p='repo/assets/js/game.min.js'
s=open(p,encoding='utf-8').read()
INJECT = '''var __zhFixSrc=function(s){
  var map=window.__zhImgMap||{};
  if(typeof s!=='string')return s;
  return s.replace(/assets\/images\/([^"'\s>]+?)\.(svg|png|webp|jpg|gif)/g,function(m,name,ext){
    if(!/[\u4e00-\u9fff]/.test(name))return m;
    var out=map[name];
    if(!out){var mm=name.match(/^(.*?)(-(?:ticket|color|bw|min|bg|icon|slot))$/);if(mm&&map[mm[1]])out=map[mm[1]]+mm[2];}
    return out?('assets/images/'+out+'.'+ext):m;
  });
};
if(window.jQuery){['prepend','append','html','before','after','replaceWith','wrap','wrapInner'].forEach(function(fn){
  var orig=jQuery.fn[fn];if(!orig)return;
  jQuery.fn[fn]=function(){var a=Array.prototype.slice.call(arguments);for(var i=0;i<a.length;i++){if(typeof a[i]==='string')a[i]=__zhFixSrc(a[i]);}return orig.apply(this,a);};
});
var __zhAttrOrig=jQuery.fn.attr;
jQuery.fn.attr=function(k,v){if(typeof k==='string'&&k.toLowerCase()==='src'&&typeof v==='string'){v=__zhFixSrc(v);}return __zhAttrOrig.apply(this,arguments);};
}
if(window.Element&&Element.prototype.setAttribute){var __zhSetAttr=Element.prototype.setAttribute;Element.prototype.setAttribute=function(n,v){if((n==='src')&&typeof v==='string'){v=__zhFixSrc(v);}return __zhSetAttr.apply(this,arguments);};}'''
if '__zhFixSrc' not in s:
    anchor='var startAllTimer;'
    i=s.find(anchor)
    s=s[:i]+INJECT+s[i:]
    print('img interceptor injected')


EXTRA = '''if(window.Element&&Element.prototype.setAttribute){var __zhSetAttr2=Element.prototype.setAttribute;Element.prototype.setAttribute=function(n,v){if((n==='src')&&typeof v==='string'){v=__zhFixSrc(v);}return __zhSetAttr2.apply(this,arguments);};}
try{var __zhDesc=Object.getOwnPropertyDescriptor(Element.prototype,'innerHTML');if(__zhDesc&&__zhDesc.set){Object.defineProperty(Element.prototype,'innerHTML',{configurable:true,get:__zhDesc.get,set:function(v){if(typeof v==='string')v=__zhFixSrc(v);return __zhDesc.set.call(this,v);}});}}catch(e){}
try{var __zhSrcDesc=Object.getOwnPropertyDescriptor(HTMLImageElement.prototype,'src');if(__zhSrcDesc&&__zhSrcDesc.set){Object.defineProperty(HTMLImageElement.prototype,'src',{configurable:true,get:__zhSrcDesc.get,set:function(v){return __zhSrcDesc.set.call(this,__zhFixSrc(v));}});}}catch(e){}'''
if '__zhSetAttr2' not in s:
    i = s.find('var startAllTimer;')
    s = s[:i] + EXTRA + s[i:]
    print('extra interceptors injected')
open(p,'w',encoding='utf-8',newline='').write(s)
