(function(){var k='ohj-lang',l;try{l=localStorage.getItem(k)}catch(e){}
if(!l)l=(navigator.language||'').toLowerCase().startsWith('ja')?'ja':'en';
function set(x){document.body.setAttribute('data-l',x);document.documentElement.lang=x;try{localStorage.setItem(k,x)}catch(e){}
var b=document.getElementById('lang');if(b)b.textContent=x==='ja'?'English':'日本語'}
document.addEventListener('DOMContentLoaded',function(){set(l);var b=document.getElementById('lang');
if(b)b.addEventListener('click',function(){l=l==='ja'?'en':'ja';set(l)});
var s=document.getElementById('line');if(s)s.href='https://social-plugins.line.me/lineit/share?url='+encodeURIComponent(location.href)})})();
