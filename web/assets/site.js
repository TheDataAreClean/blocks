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
d.querySelectorAll('.btn:has(.t2)').forEach(function(b){b.onclick=function(){var e=b.dataset.copy?d.getElementById(b.dataset.copy):b.parentNode.querySelector('code');if(!e||!navigator.clipboard)return;navigator.clipboard.writeText(e.value!==undefined?e.value:e.innerText).then(function(){b.classList.add('done');setTimeout(function(){b.classList.remove('done')},1500)},function(){})}});
function esc(t){return String(t).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
var inp=$('.search input'),res=$('.results'),idx=null;if(inp&&res){
function load(cb){if(idx)return cb();fetch('/search.json').then(function(r){return r.json()}).then(function(j){idx=j;cb()}).catch(function(){})}
function find(){var q=inp.value.trim().toLowerCase();if(!q){res.classList.remove('on');return}
var w=q.split(/\s+/),out=[];idx.forEach(function(p){var h=(p.t+' '+p.x).toLowerCase(),s=0;for(var i=0;i<w.length;i++){if(h.indexOf(w[i])<0){s=-1;break}s+=p.t.toLowerCase().indexOf(w[i])>=0?5:1}if(s>0)out.push([s,p])});
out.sort(function(a,b){return b[0]-a[0]});res.innerHTML=out.slice(0,8).map(function(o){var p=o[1];return '<a href="'+esc(p.u)+'">'+esc(p.t)+'<small>'+esc(p.d)+'</small></a>'}).join('')||'<a>No matches</a>';res.classList.add('on')}
inp.addEventListener('input',function(){load(find)});inp.addEventListener('focus',function(){load(function(){})});
d.addEventListener('click',function(e){if(!e.target.closest('.search'))res.classList.remove('on')});
d.addEventListener('keydown',function(e){if(e.key==='Escape'){res.classList.remove('on');d.body.classList.remove('menu')}if(e.key==='/'&&d.activeElement===d.body){e.preventDefault();inp.focus()}})}
d.addEventListener('keydown',function(e){if(e.key==='Escape'){var t=$('.web-top.open');if(t){t.classList.remove('open');var b=$('.navtoggle');if(b)b.setAttribute('aria-expanded',false)}}});
})();
