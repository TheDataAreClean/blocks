(function(){
var d=document,root=d.documentElement,$=function(s,r){return(r||d).querySelector(s)};
function dark(){return root.dataset.theme?root.dataset.theme==='dark':matchMedia('(prefers-color-scheme: dark)').matches}
var tb=$('.theme');function icon(){tb.dataset.m=dark()?'d':'l';tb.setAttribute('aria-label',dark()?'Switch to light mode':'Switch to dark mode')}
var mq=matchMedia('(prefers-color-scheme: dark)');icon();
tb.onclick=function(){var want=dark()?'light':'dark';if(want===(mq.matches?'dark':'light')){delete root.dataset.theme;try{localStorage.removeItem('theme')}catch(e){}}else{root.dataset.theme=want;try{localStorage.setItem('theme',want)}catch(e){}}icon()};
if(mq.addEventListener)mq.addEventListener('change',icon);
var yd=$('.yard'),ya=d.querySelectorAll('.yard');if(yd&&'IntersectionObserver'in window&&!matchMedia('(prefers-reduced-motion: reduce)').matches){ya.forEach(function(y){y.classList.add('pre')});new IntersectionObserver(function(e,o){if(e[0].isIntersecting){ya.forEach(function(y){y.classList.remove('pre');y.classList.add('fall')});o.disconnect()}},{threshold:.35}).observe(yd)}
d.querySelectorAll('.chips').forEach(function(c){var t=c.parentNode;c.onclick=function(e){var b=e.target.closest('.chip');if(!b)return;c.querySelectorAll('.chip').forEach(function(x){x.classList.toggle('on',x===b)});var f=b.dataset.f;t.querySelectorAll('[data-g]').forEach(function(n){n.hidden=!(f==='all'||n.dataset.g===f)})}});
var mb=$('.menubtn');if(mb)mb.onclick=function(){var o=d.body.classList.toggle('menu');mb.setAttribute('aria-expanded',o)};
var nb=$('.navtoggle');if(nb){var tp=nb.closest('.web-top');nb.onclick=function(){var o=tp.classList.toggle('open');nb.setAttribute('aria-expanded',o);nb.setAttribute('aria-label',o?'Close menu':'Open menu')};tp.querySelectorAll('.webnav a').forEach(function(a){a.addEventListener('click',function(){tp.classList.remove('open');nb.setAttribute('aria-expanded',false)})})}
d.querySelectorAll('.btn:has(.t2)').forEach(function(b){b.onclick=function(){if(b.dataset.md){if(!navigator.clipboard)return;fetch(b.dataset.md).then(function(r){return r.text()}).then(function(t){return navigator.clipboard.writeText(t)}).then(function(){b.classList.add('done');setTimeout(function(){b.classList.remove('done')},1500)},function(){});return}var e=b.dataset.copy?d.getElementById(b.dataset.copy):b.parentNode.querySelector('code');if(!e||!navigator.clipboard)return;navigator.clipboard.writeText(e.value!==undefined?e.value:e.innerText).then(function(){b.classList.add('done');setTimeout(function(){b.classList.remove('done')},1500)},function(){})}});
function esc(t){return String(t).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
var inp=$('.search input'),res=$('.results'),sb=$('.searchbtn'),box=$('.sbox'),idx=null;if(inp&&res&&sb&&box){
function load(cb){if(idx)return cb();fetch('/search.json').then(function(r){return r.json()}).then(function(j){idx=j;cb()}).catch(function(){})}
function hl(t,w){var h=esc(t);w.forEach(function(x){if(!x)return;var r=new RegExp('('+esc(x).replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+')','gi');h=h.replace(r,function(m,a,o,s){var pre=s.lastIndexOf('<',o),post=s.lastIndexOf('>',o);var am=s.lastIndexOf('&',o),sc=s.lastIndexOf(';',o);return pre>post||am>sc?m:'<mark>'+m+'</mark>'})});return h}
function snip(p,w){var x=p.x,l=x.toLowerCase(),k=-1;for(var i=0;i<w.length;i++){var j=l.indexOf(w[i]);if(j>=0&&(k<0||j<k))k=j}if(k<0)return p.d;var a=Math.max(0,k-40),e=Math.min(x.length,k+90);return(a?'… ':'')+x.slice(a,e).trim()+(e<x.length?' …':'')}
function find(){var q=inp.value.trim().toLowerCase();if(!q){res.classList.remove('on');res.innerHTML='';return}
var w=q.split(/\s+/),out=[];idx.forEach(function(p){var h=(p.t+' '+p.x).toLowerCase(),s=0;for(var i=0;i<w.length;i++){if(h.indexOf(w[i])<0){s=-1;break}s+=p.t.toLowerCase().indexOf(w[i])>=0?5:1}if(s>0)out.push([s,p])});
out.sort(function(a,b){return b[0]-a[0]});res.innerHTML=out.slice(0,8).map(function(o){var p=o[1];return '<a href="'+esc(p.u)+'">'+esc(p.t)+'<small>'+hl(snip(p,w),w)+'</small></a>'}).join('')||'<p class=muted style="margin:0;padding:var(--s3)">No matches</p>';res.classList.add('on')}
function openS(){box.hidden=false;sb.setAttribute('aria-expanded',true);d.body.classList.remove('menu');if(mb)mb.setAttribute('aria-expanded',false);load(function(){});inp.focus();inp.select()}
function closeS(back){box.hidden=true;sb.setAttribute('aria-expanded',false);res.classList.remove('on');if(back)sb.focus()}
sb.onclick=function(){box.hidden?openS():closeS(true)};
if(mb)mb.addEventListener('click',function(){closeS(false)});
inp.addEventListener('input',function(){load(find)});
inp.addEventListener('keydown',function(e){if(e.key==='ArrowDown'){var a=$('a',res);if(a){e.preventDefault();a.focus()}}if(e.key==='Enter'){var a2=$('a',res);if(a2)location.href=a2.getAttribute('href')}});
res.addEventListener('keydown',function(e){var a=e.target.closest('a');if(!a)return;if(e.key==='ArrowDown'&&a.nextElementSibling){e.preventDefault();a.nextElementSibling.focus()}if(e.key==='ArrowUp'){e.preventDefault();(a.previousElementSibling||inp).focus()}});
d.addEventListener('click',function(e){if(!box.hidden&&!e.target.closest('.search'))closeS(false)});
d.addEventListener('keydown',function(e){if(e.key==='Escape'){if(!box.hidden)closeS(true);d.body.classList.remove('menu');if(mb)mb.setAttribute('aria-expanded',false)}if(e.key==='/'&&box.hidden&&!/^(INPUT|TEXTAREA|SELECT)$/.test(d.activeElement.tagName)&&!d.activeElement.isContentEditable){e.preventDefault();openS()}})}
d.addEventListener('keydown',function(e){if(e.key==='Escape'){var t=$('.web-top.open');if(t){t.classList.remove('open');var b=$('.navtoggle');if(b)b.setAttribute('aria-expanded',false)}}});
var tt=$('.totop');if(tt){var sh=function(){tt.hidden=(window.pageYOffset||root.scrollTop)<700};sh();addEventListener('scroll',sh,{passive:true});tt.onclick=function(){scrollTo({top:0,behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'});var m=$('#main');if(m){m.setAttribute('tabindex','-1');m.focus({preventScroll:true})}}}
})();
