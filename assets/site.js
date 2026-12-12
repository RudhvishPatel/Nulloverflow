(function(){
  var d=document, b=d.body;
  // mobile menu
  var btn=d.querySelector('.menu-btn');
  if(btn){btn.addEventListener('click',function(){
    var open=b.classList.toggle('menu-open');
    btn.setAttribute('aria-expanded',open?'true':'false');
    btn.firstChild.nodeValue=open?'Close ':'Menu ';
  });
  d.querySelectorAll('.nav a').forEach(function(a){a.addEventListener('click',function(){b.classList.remove('menu-open');btn.setAttribute('aria-expanded','false');btn.firstChild.nodeValue='Menu ';});});}
  // header takes the colour of the section under it (lime hero vs cream)
  var hdr=d.querySelector('.hdr'), first=d.querySelector('[data-hdr]');
  function tint(){ if(!hdr||!first) return;
    var r=first.getBoundingClientRect();
    var on=r.bottom>hdr.offsetHeight; hdr.style.setProperty('--bg', on ? getComputedStyle(first).backgroundColor : '');
    hdr.classList.toggle('dark', on && first.classList.contains('dark'));
  }
  tint(); addEventListener('scroll',tint,{passive:true});
  // reveal on scroll
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}});},{rootMargin:'0px 0px -8% 0px'});
    d.querySelectorAll('.rv').forEach(function(el){io.observe(el);});
  } else { d.querySelectorAll('.rv').forEach(function(el){el.classList.add('in');}); }
  // only one FAQ open at a time within a list
  d.querySelectorAll('.faq').forEach(function(f){
    f.addEventListener('toggle',function(e){ if(e.target.open){ f.querySelectorAll('details[open]').forEach(function(o){ if(o!==e.target) o.open=false; }); } },true);
  });
})();
