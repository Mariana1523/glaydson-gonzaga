(function(){
  var rises = [].slice.call(document.querySelectorAll('.rise'));
  var bar = document.getElementById('progress');
  var links = [].slice.call(document.querySelectorAll('.index a'));
  var secs = links.map(function(a){ return document.querySelector(a.getAttribute('href')); });
  var ticking = false;

  function reveal(){
    var vh = window.innerHeight || document.documentElement.clientHeight;
    for(var i = rises.length - 1; i >= 0; i--){
      var el = rises[i];
      var r = el.getBoundingClientRect();
      if(r.top < vh * 0.9 && r.bottom > -40){ el.classList.add('in'); rises.splice(i,1); }
    }
  }
  function nav(){
    var h = document.documentElement;
    var max = h.scrollHeight - h.clientHeight;
    if(bar) bar.style.width = (max>0 ? (h.scrollTop/max*100) : 0) + '%';
    var mid = h.scrollTop + (window.innerHeight||0)*0.4, idx = 0;
    secs.forEach(function(s,i){ if(s && s.offsetTop <= mid) idx = i; });
    links.forEach(function(a,i){ a.classList.toggle('active', i===idx); });
  }
  function onScroll(){
    if(ticking) return; ticking = true;
    (window.requestAnimationFrame||function(f){setTimeout(f,16);})(function(){ reveal(); nav(); ticking = false; });
  }

  window.addEventListener('scroll', onScroll, {passive:true});
  window.addEventListener('resize', onScroll);
  window.addEventListener('touchmove', onScroll, {passive:true});
  window.addEventListener('orientationchange', onScroll);
  window.addEventListener('load', function(){ reveal(); nav(); });
  // initial passes (covers above-the-fold content on iOS Safari)
  reveal(); nav();
  setTimeout(function(){ reveal(); nav(); }, 300);
  // ultimate safety net: never leave content invisible
  setTimeout(function(){ rises.forEach(function(el){ el.classList.add('in'); }); rises.length = 0; }, 4000);
})();
