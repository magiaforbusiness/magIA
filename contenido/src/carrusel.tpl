<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>MagIA · carruseles</title>
<meta name="viewport" content="width=1080">
<!-- Diapositivas 1080×1350 (4:5). Se abre con ?c=<carrusel>&s=<n>. Datos en carruseles.json (embebidos abajo por compose-carrusel.py). -->
<style>
:root{--ink:#fff;--g1:#e3dada;--g2:#c2c2c2;--sky:#38c3ee;--deep:#0a6cd6}
*{box-sizing:border-box}
html,body{margin:0;width:1080px;height:1350px;overflow:hidden;background:#050608}
body{font-family:Inter,system-ui,sans-serif;color:#fff;-webkit-font-smoothing:antialiased}
#slide{position:absolute;left:0;top:0;width:1080px;height:1350px;overflow:hidden}
#bg{position:absolute;left:0;top:-285px;width:1080px;height:1920px}
.abs{position:absolute}
.logo{display:flex;align-items:center;justify-content:center;gap:64px;font-weight:800;font-size:138px;letter-spacing:-.02em;line-height:1;white-space:nowrap;position:absolute;left:0;width:1080px}
.logo b{color:var(--sky)}
.mark{width:270px;height:270px;overflow:visible}
.mark .br{fill:none;stroke:#fff;stroke-width:2.6;stroke-linecap:round}
.mark .st{fill:#38c3ee;fill-opacity:.15;stroke:#38c3ee;stroke-width:2;stroke-linejoin:round;stroke-dasharray:140}
.mark .ln{stroke:#38c3ee;stroke-width:1.5}
.mark .nd{fill:#fff;transform-box:fill-box;transform-origin:center}
.mark .core{fill:#38c3ee;transform-box:fill-box;transform-origin:center;filter:drop-shadow(0 0 4px #38c3ee)}
#top{position:absolute;left:60px;top:46px;width:960px;height:64px}
#top .small{position:absolute;left:0;top:0;transform:scale(.24);transform-origin:0 0;width:1080px;height:270px}
#cnt{position:absolute;right:0;top:12px;font-weight:800;font-size:30px;letter-spacing:.24em;color:var(--sky)}
#bar{position:absolute;left:60px;right:60px;top:1308px;height:6px;display:flex;gap:8px}
#bar i{flex:1;border-radius:3px;background:rgba(255,255,255,.16)}#bar i.on{background:linear-gradient(90deg,#0a6cd6,#38c3ee);box-shadow:0 0 12px rgba(56,195,238,.7)}
#hint{position:absolute;right:60px;top:1252px;font-weight:800;font-size:30px;letter-spacing:.18em;color:var(--g1);text-transform:uppercase}
.big{position:absolute;left:0;width:1080px;text-align:center;font-weight:900;text-transform:uppercase;letter-spacing:-.03em;line-height:.98;white-space:nowrap}
.big span{display:block}.big b{color:var(--sky);font-weight:900}
.q{position:absolute;left:90px;width:900px;text-align:center;font-weight:800;font-size:60px;line-height:1.08;letter-spacing:-.02em}
.txt{position:absolute;left:100px;width:880px;text-align:center;font-weight:500;line-height:1.28;color:var(--g1)}
.pcard{position:absolute;left:110px;top:190px;width:860px;height:700px;border-radius:44px;padding:48px}
.bw{width:100%;height:100%;border-radius:24px;background:#0b0d12;overflow:hidden;box-shadow:0 30px 80px rgba(0,0,0,.45)}
.bar{height:60px;background:#1b1d22;display:flex;align-items:center;gap:12px;padding:0 22px}
.bar b{width:15px;height:15px;border-radius:50%;background:#ff5f57}.bar b:nth-child(2){background:#febc2e}.bar b:nth-child(3){background:#28c840}
.bar .url{margin-left:14px;flex:1;height:32px;border-radius:16px;background:#2c2f36;color:#a3a3ab;font-size:21px;font-weight:500;line-height:32px;padding:0 18px;overflow:hidden;white-space:nowrap}
.pv{position:relative;height:calc(100% - 60px)}
.pv svg{position:absolute;left:0;top:0;width:100%;height:100%}
.pv strong{position:absolute;left:34px;right:34px;bottom:66px;font-size:52px;line-height:1.04;font-weight:900;letter-spacing:-.025em;color:#fff;text-shadow:0 4px 24px rgba(0,0,0,.55)}
.pv span{position:absolute;left:34px;bottom:28px;font-size:24px;font-weight:800;letter-spacing:.16em;text-transform:uppercase;color:rgba(255,255,255,.85)}
.wa{position:absolute;left:130px;width:820px;border:2px solid rgba(56,195,238,.7);border-radius:999px;padding:30px 20px;text-align:center;background:rgba(10,108,214,.14);box-shadow:0 0 60px rgba(56,195,238,.22) inset}
.wa small{display:block;font-size:38px;font-weight:600;color:var(--g1)}
.wa strong{display:block;font-size:70px;font-weight:900;letter-spacing:-.01em;margin-top:4px}
.item{position:absolute;left:210px;width:800px;font-weight:800;font-size:66px;line-height:1.04;letter-spacing:-.02em}
.safe{display:none}
</style>
</head>
<body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<filter id="gl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<linearGradient id="gr" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#0a6cd6"/><stop offset="1" stop-color="#38c3ee"/></linearGradient>
</defs></svg>
<template id="logo-tpl">__LOGO__</template>
<div id="slide"><canvas id="bg" width="1080" height="1920"></canvas><div id="body"></div><div id="top"></div><div id="hint">Desliza →</div><div id="bar"></div></div>
<script>
const CAR=__DATA__;
__HELPERS__
__LOGOJS__
__NET__
__ICONS__
const SERV=[{p:''},{p:''},{p:''},{p:''}];
const panels=[0,1,2,3].map(i=>{const d=document.createElement('div');d.innerHTML=`<svg class="ico" viewBox="0 0 400 400">${ICONS[i]}</svg>`;document.body.appendChild(d);d.style.cssText='position:absolute;left:-9999px';return d});
__CRM__
__ICONFN__
__ART__
const bg=$('#bg').getContext('2d');
function drawBG(alpha){const g=bg;g.setTransform(1,0,0,1,0,0);g.fillStyle='#050608';g.fillRect(0,0,W,H);
  const rg=g.createRadialGradient(CX,CY,50,CX,CY,1300);rg.addColorStop(0,'#1b1f27');rg.addColorStop(.55,'#0d1016');rg.addColorStop(1,'#050608');g.fillStyle=rg;g.fillRect(0,0,W,H);
  const r=g.createRadialGradient(CX,CY-100,0,CX,CY-100,640);r.addColorStop(0,'rgba(56,195,238,'+(.22*alpha/.9)+')');r.addColorStop(1,'rgba(10,108,214,0)');g.fillStyle=r;g.fillRect(0,0,W,H);
  const pts=nodes.map(n=>({x:n.bx+Math.sin(n.ph)*4,y:n.by+Math.cos(n.ph)*4,s:n.s})),D=105;g.lineWidth=1.6;
  for(let i=0;i<pts.length;i++){const a=pts[i];for(let j=i+1;j<pts.length;j++){const b=pts[j],dx=a.x-b.x;if(dx>D||dx<-D)continue;const d=Math.hypot(dx,a.y-b.y);if(d<D){const al=(1-d/D)*.55*Math.min(a.s,b.s)*alpha;if(al<.01)continue;g.strokeStyle='rgba(56,195,238,'+al+')';g.beginPath();g.moveTo(a.x,a.y);g.lineTo(b.x,b.y);g.stroke()}}}
  pts.forEach(p=>{g.fillStyle='rgba(255,255,255,'+((.3+.5*p.s)*Math.min(1,alpha*1.2))+')';g.beginPath();g.arc(p.x,p.y,2.6*p.s+.9,0,7);g.fill()});
  g.globalAlpha=.035;g.fillStyle=g.createPattern(grain,'repeat');g.fillRect(0,0,W,H);g.globalAlpha=1}
const fit=(el,max,px)=>{el.style.fontSize=max+'px';const r=document.createRange();r.selectNodeContents(el);const w=r.getBoundingClientRect().width;if(w>px)el.style.fontSize=Math.floor(max*px/w)+'px'};
const h=(s)=>{const d=document.createElement('div');d.innerHTML=s;return d.firstElementChild};
function bigBlock(lines,top,max,px,skyLast){lines=lines.map(l=>l.replace(/MagIA/g,'Mag<b>IA</b>'));const d=h(`<div class="big" style="top:${top}px">${lines.map((l,i)=>`<span${skyLast&&i===lines.length-1?' style="color:#38c3ee"':''}>${l}</span>`).join('')}</div>`);return {d,fit(){const sp=[...d.querySelectorAll('span')];sp.forEach(x=>x.style.display='inline-block');d.style.fontSize=max+'px';const w=Math.max(...sp.map(x=>{const r=document.createRange();r.selectNodeContents(x);return r.getBoundingClientRect().width}));d.style.fontSize=(w>px?Math.floor(max*px/w):max)+'px';sp.forEach(x=>x.style.display='block')}}}
function slide(name,n){
  const list=CAR[name],s=list[n-1],body=$('#body');body.innerHTML='';
  drawBG(s.t==='cover'||s.t==='cta'?.9:.4);
  $('#top').innerHTML='<div class="small"></div><div id="cnt">'+String(n).padStart(2,'0')+' / '+String(list.length).padStart(2,'0')+'</div>';
  const L=mkLogo($('#top .small'),0);animLogo(L,10,0);L.st.style.strokeDashoffset=0;L.st.style.fillOpacity=.15;L.word.style.opacity=1;L.word.style.letterSpacing='-.02em';L.word.style.transform='none';
  $('#bar').innerHTML=list.map((_,i)=>`<i class="${i<=n-1?'on':''}"></i>`).join('');
  $('#hint').style.display=n<list.length?'block':'none';
  const add=e=>{body.appendChild(e);return e};
  if(s.t==='cover'){const b=bigBlock(s.l,380,210,900,true);add(b.d);b.fit();
    const tot=b.d.getBoundingClientRect().height;b.d.style.top=(560-tot/2)+'px';
    add(h(`<div class="txt" style="top:${560+tot/2+50}px;font-size:46px">${s.sub}</div>`))}
  if(s.t==='icon'){const p=panels[s.k],ico=p.querySelector('.ico');ico.style.cssText='position:absolute;left:300px;top:150px;width:480px;height:480px;overflow:visible';add(ico);setIcon(ico,9,s.k);updateIcon(s.k,2.6,ico);
    const q=add(h(`<div class="q" style="top:650px;color:#38c3ee">${s.q}</div>`));
    const b=bigBlock(s.a.map(x=>x.replace(/\bIA\b/,'<b>IA</b>')),q.getBoundingClientRect().bottom?0:0,104,920,false);add(b.d);b.fit();
    const qb=q.getBoundingClientRect().bottom;b.d.style.top=(qb+22)+'px';const bb=b.d.getBoundingClientRect().bottom;
    add(h(`<div class="txt" style="top:${bb+26}px;font-size:40px">${s.p}</div>`))}
  if(s.t==='svc'){const p=panels[s.k],ico=p.querySelector('.ico');ico.style.cssText='position:absolute;left:340px;top:130px;width:400px;height:400px;overflow:visible';add(ico);setIcon(ico,9,s.k);updateIcon(s.k,2.6,ico);
    const b=bigBlock(s.a.map(x=>x.replace(/\bIA\b/,'<b>IA</b>')),560,100,920,false);add(b.d);b.fit();let y=b.d.getBoundingClientRect().bottom+44;
    s.items.forEach(it=>{add(h(`<div class="abs" style="left:150px;top:${y+16}px;width:14px;height:14px;border-radius:50%;background:#38c3ee;box-shadow:0 0 14px #38c3ee"></div>`));const e=add(h(`<div class="abs" style="left:190px;width:820px;top:${y}px;font-weight:700;font-size:42px;line-height:1.1;color:#fff">${it}</div>`));y+=Math.max(66,e.getBoundingClientRect().height)+22});}
  if(s.t==='step'){add(h(`<div class="big" style="top:130px;font-size:380px;color:transparent;-webkit-text-stroke:5px #38c3ee">${s.n}</div>`));
    const b=bigBlock(s.a,570,136,900,false);add(b.d);b.fit();const bb=b.d.getBoundingClientRect().bottom;
    add(h(`<div class="txt" style="top:${bb+36}px;font-size:50px">${s.p}</div>`))}
  if(s.t==='list'){const b=bigBlock([s.title],200,150,900,false);add(b.d);b.fit();let y=470;
    s.items.forEach((it,i)=>{add(h(`<div class="item" style="top:${y}px">${it}</div>`));y+=170});
    add(h(`<svg class="abs" style="left:0;top:0" width="1080" height="1350">${s.items.map((_,i)=>`<circle cx="140" cy="${470+i*170+34}" r="16" fill="#050608" stroke="#38c3ee" stroke-width="3"/><circle cx="140" cy="${470+i*170+34}" r="7" fill="#38c3ee"/>`).join('')}<path d="M140 504V${470+(s.items.length-1)*170+34}" stroke="#38c3ee" stroke-width="3" opacity=".6" fill="none"/></svg>`));
    if(s.note)add(h(`<div class="txt" style="top:${470+s.items.length*170+10}px;font-size:38px;color:#c2c2c2">${s.note}</div>`))}
  if(s.t==='proj'){const p=projects[s.i];
    add(h(`<div class="pcard" style="background:${p.bg}"><div class="bw"><div class="bar"><b></b><b></b><b></b><span class="url">${host(p.u)}</span></div><div class="pv">${p.crm?crmArt:art(p.a,p.b,s.i)}<strong${p.crm?' style="color:#0e1726;text-shadow:none;left:25%"':''}>${p.h}</strong><span${p.crm?' style="color:#0a6cd6;text-shadow:none;left:25%"':''}>${p.k==='app'?'App':'Web'}</span></div></div></div>`));
    add(h(`<div class="big" style="top:950px;font-size:64px;text-transform:none;letter-spacing:-.025em;line-height:1.05"><span style="white-space:normal;padding:0 70px">${p.n}</span></div>`));
    add(h(`<div class="txt" style="top:1085px;font-size:42px">${p.t.charAt(0).toUpperCase()+p.t.slice(1)}</div>`))}
  if(s.t==='cta'){const L2=mkLogo(add(h('<div></div>')),250);animLogo(L2,10,0);L2.st.style.strokeDashoffset=0;L2.st.style.fillOpacity=.15;L2.word.style.opacity=1;L2.word.style.letterSpacing='-.02em';L2.word.style.transform='none';
    const b=bigBlock([s.text],650,84,900,false);b.d.style.textTransform='none';b.d.style.fontWeight='800';add(b.d);
    b.d.querySelector('span').style.whiteSpace='normal';b.d.style.padding='0 90px';b.d.style.fontSize='80px';
    const bb=b.d.getBoundingClientRect().bottom;add(h(`<div class="wa" style="top:${bb+40}px"><small>Escríbenos por WhatsApp</small><strong>+34 614 234 064</strong></div>`))}
}
window.slide=slide;window.CAR=CAR;
const P=new URLSearchParams(location.search);
(document.fonts?document.fonts.ready:Promise.resolve()).then(()=>{slide(P.get('c')||'necesidades',+(P.get('s')||1));window.READY=true});
</script>
</body>
</html>
