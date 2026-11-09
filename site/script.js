/* 페이지 진입 시 항상 최상단에서 시작 (해시가 있으면 해당 위치로) */
(function(){
  if('scrollRestoration' in history) history.scrollRestoration='manual';
  var root=document.documentElement;
  function toTop(){
    if(location.hash) return;
    var prev=root.style.scrollBehavior;
    root.style.scrollBehavior='auto';
    window.scrollTo(0,0); root.scrollTop=0;
    if(document.body) document.body.scrollTop=0;
    root.style.scrollBehavior=prev;
  }
  toTop();
  document.addEventListener('DOMContentLoaded',toTop);
  window.addEventListener('load',toTop);
  window.addEventListener('pageshow',function(e){ if(e.persisted) toTop(); });
})();

/* 카테고리 탭 — 눌러서 해당 사업으로 들어가기 */
(function(){
  var tabs=[].slice.call(document.querySelectorAll('.cats button'));
  if(!tabs.length) return;
  function show(t){
    tabs.forEach(function(x){x.setAttribute('aria-selected','false');x.tabIndex=-1});
    t.setAttribute('aria-selected','true');t.tabIndex=0;
    document.querySelectorAll('.pane').forEach(function(p){p.classList.remove('on');p.hidden=true});
    var p=document.getElementById(t.getAttribute('aria-controls'));
    if(p){p.hidden=false;p.classList.add('on')}
  }
  tabs.forEach(function(t,i){
    t.tabIndex=t.getAttribute('aria-selected')==='true'?0:-1;
    t.addEventListener('click',function(){show(t)});
    t.addEventListener('keydown',function(e){
      var d=e.key==='ArrowDown'||e.key==='ArrowRight'?1:(e.key==='ArrowUp'||e.key==='ArrowLeft'?-1:0);
      if(!d) return;
      e.preventDefault();
      var n=tabs[(i+d+tabs.length)%tabs.length];show(n);n.focus();
    });
  });
})();

/* 언어 선택 드롭다운 */
(function(){
  var btn=document.getElementById('langBtn');
  if(!btn) return;
  var menu=btn.nextElementSibling;
  var open=function(s){btn.setAttribute('aria-expanded',s?'true':'false')};
  btn.addEventListener('click',function(e){
    e.stopPropagation();
    open(btn.getAttribute('aria-expanded')!=='true');
  });
  menu.addEventListener('click',function(e){
    var a=e.target.closest('a'); if(!a) return;
    var hr=a.getAttribute('href');
    if(hr&&hr.charAt(0)!=='#'){ return; }
    e.preventDefault();
    menu.querySelectorAll('a').forEach(function(x){x.removeAttribute('aria-current')});
    a.setAttribute('aria-current','true');
    document.documentElement.lang=a.getAttribute('hreflang');
    var bl=document.getElementById('brandLogo');
    if(bl) bl.src=a.getAttribute('data-logo')||'img/logo-ko.png';
    open(false);
  });
  document.addEventListener('click',function(){open(false)});
  document.addEventListener('keydown',function(e){
    if(e.key==='Escape'){open(false);btn.focus()}
  });
})();

document.querySelectorAll('[data-copy]').forEach(function(b){
  b.addEventListener('click',function(){
    var t=b.getAttribute('data-copy'),o=b.textContent,ok=b.getAttribute('data-done')||'복사되었습니다';
    var done=function(m){b.textContent=m;setTimeout(function(){b.textContent=o},2000)};
    try{navigator.clipboard.writeText(t).then(function(){done(ok)})
      .catch(function(){done('1005-004-624265')})}catch(e){done('1005-004-624265')}
  });
});

/* 상세 페이지 서브탭 — 스크롤 위치에 따라 활성 표시 */
(function(){
  var tabs=[].slice.call(document.querySelectorAll('.subtabs a[href^="#"]'));
  if(!tabs.length) return;
  var secs=tabs.map(function(t){return document.querySelector(t.getAttribute('href'))}).filter(Boolean);
  if(!secs.length) return;
  function sync(){
    var y=window.scrollY+170, cur=secs[0];
    secs.forEach(function(s){ if(s.offsetTop<=y) cur=s; });
    tabs.forEach(function(t){ t.classList.toggle('on', t.getAttribute('href')==='#'+cur.id); });
  }
  window.addEventListener('scroll',sync,{passive:true});
  window.addEventListener('resize',sync); sync();
})();
