<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>MagIA · motor de vídeos</title>
<meta name="viewport" content="width=1080">
<!-- Motor de vídeos 1080×1920 a 30 fps. Se abre con ?v=<nombre del guion>. No usa el reloj real:
     window.render(f) pinta el fotograma f del guion scripts/<nombre>.js (generado por build.py). -->
<script>document.write('<script src="scripts/'+(new URLSearchParams(location.search).get('v')||'necesidad-web')+'.js"><\/script>')</script>
<style>
:root{--bg:#1b1f27;--ink:#fff;--g1:#e3dada;--g2:#c2c2c2;--sky:#38c3ee;--deep:#0a6cd6}
*{box-sizing:border-box}
html,body{margin:0;width:1080px;height:1920px;overflow:hidden;background:#050608}
body{font-family:Inter,system-ui,sans-serif;color:var(--ink);-webkit-font-smoothing:antialiased}
#stage{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden;background:#050608}
canvas{position:absolute;left:0;top:0;width:1080px;height:1920px}
#fx{mix-blend-mode:screen;pointer-events:none}
#cam{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:540px 960px}
.sc{position:absolute;left:0;top:0;width:1080px;height:1920px;display:none}
h1,h2,h3,p{margin:0}
.logo{display:flex;align-items:center;justify-content:center;gap:64px;font-weight:800;font-size:138px;letter-spacing:-.02em;line-height:1;white-space:nowrap;position:absolute;left:0;width:1080px}
.logo b{color:var(--sky)}
.mark{width:270px;height:270px;overflow:visible}
.mark .br{fill:none;stroke:#fff;stroke-width:2.6;stroke-linecap:round}
.mark .st{fill:#38c3ee;fill-opacity:.15;stroke:#38c3ee;stroke-width:2;stroke-linejoin:round;stroke-dasharray:140}
.mark .ln{stroke:#38c3ee;stroke-width:1.5}
.mark .nd{fill:#fff;transform-box:fill-box;transform-origin:center}
.mark .core{fill:#38c3ee;transform-box:fill-box;transform-origin:center;filter:drop-shadow(0 0 4px #38c3ee)}

.hk{position:absolute;left:0;width:1080px;text-align:center;font-weight:900;text-transform:uppercase;letter-spacing:-.035em;line-height:1;white-space:nowrap;will-change:transform}
.hk.sky{color:var(--sky)}

.bgw{position:absolute;left:0;top:360px;white-space:nowrap;font-weight:900;font-size:430px;line-height:1;letter-spacing:-.04em;color:transparent;-webkit-text-stroke:3px rgba(56,195,238,.26);text-transform:uppercase}
.svc{position:absolute;left:0;top:0;width:1080px;height:1920px}
.svc .ico{position:absolute;left:250px;top:330px;width:580px;height:580px;overflow:visible}
.svc h2{position:absolute;left:60px;width:960px;top:980px;text-align:center;font-weight:900;text-transform:uppercase;letter-spacing:-.025em;line-height:1.02;white-space:nowrap}
.svc h2 span{display:block}
.svc h2 b{color:var(--sky);font-weight:900}
.svc p.ln1{position:absolute;left:110px;width:860px;top:1245px;text-align:center;font-weight:500;font-size:46px;line-height:1.28;color:var(--g1)}

.l-title{position:absolute;left:0;width:1080px;top:350px;text-align:center;font-weight:900;text-transform:uppercase;line-height:.98;letter-spacing:-.03em;white-space:nowrap}
.item{position:absolute;left:226px;width:810px}
.item i{display:block;font-style:normal;color:var(--sky);font-weight:800;font-size:34px;letter-spacing:.24em;margin-bottom:8px}
.item div{font-weight:800;font-size:64px;line-height:1.04;letter-spacing:-.02em}
.item.big div{font-weight:900;text-transform:uppercase;font-size:76px;line-height:1.03;letter-spacing:-.025em}

.pcard{position:absolute;left:110px;top:340px;width:860px;height:800px;border-radius:44px;padding:52px}
.bw{width:100%;height:100%;border-radius:24px;background:#0b0d12;overflow:hidden;box-shadow:0 30px 80px rgba(0,0,0,.45)}
.bar{height:64px;background:#1b1d22;display:flex;align-items:center;gap:12px;padding:0 24px}
.bar b{width:16px;height:16px;border-radius:50%;background:#ff5f57}.bar b:nth-child(2){background:#febc2e}.bar b:nth-child(3){background:#28c840}
.bar .url{margin-left:16px;flex:1;height:34px;border-radius:17px;background:#2c2f36;color:#a3a3ab;font-size:22px;font-weight:500;line-height:34px;padding:0 20px;overflow:hidden;white-space:nowrap}
.pv{position:relative;height:calc(100% - 64px)}
.pv svg{position:absolute;left:0;top:0;width:100%;height:100%}
.pv strong{position:absolute;left:36px;right:36px;bottom:70px;font-size:56px;line-height:1.04;font-weight:900;letter-spacing:-.025em;color:#fff;text-shadow:0 4px 24px rgba(0,0,0,.55)}
.pv span{position:absolute;left:36px;bottom:30px;font-size:26px;font-weight:800;letter-spacing:.16em;text-transform:uppercase;color:rgba(255,255,255,.85);text-shadow:0 2px 12px rgba(0,0,0,.6)}
.pcap{position:absolute;left:90px;width:900px;top:1190px;text-align:center}
.pcap b{display:block;font-size:58px;font-weight:900;letter-spacing:-.025em;line-height:1.05}
.pcap span{display:block;margin-top:12px;font-size:40px;font-weight:500;color:var(--g1)}
.pcount{position:absolute;left:0;width:1080px;top:1360px;text-align:center;color:var(--sky);font-weight:800;font-size:32px;letter-spacing:.3em}

.tag{position:absolute;left:90px;width:900px;text-align:center;font-weight:800;font-size:70px;line-height:1.08;letter-spacing:-.025em;top:980px}
.wa{position:absolute;left:140px;width:800px;top:1200px;border:2px solid rgba(56,195,238,.7);border-radius:999px;padding:30px 20px;text-align:center;background:rgba(10,108,214,.14)}
.wa small{display:block;font-size:38px;font-weight:600;color:var(--g1)}
.wa strong{display:block;font-size:68px;font-weight:900;letter-spacing:-.01em;margin-top:4px}
#ping{position:absolute;left:140px;width:800px;top:1200px;border:3px solid #38c3ee;border-radius:999px}
#prog{position:absolute;left:60px;top:292px;width:960px;height:6px;border-radius:3px;background:rgba(255,255,255,.14);z-index:20}
#prog i{display:block;height:100%;border-radius:3px;background:linear-gradient(90deg,#0a6cd6,#38c3ee);box-shadow:0 0 14px rgba(56,195,238,.8)}
.safe{position:absolute;left:0;width:1080px;background:rgba(255,0,0,.25);z-index:50;display:none}
</style>
</head>
<body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<filter id="gl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<linearGradient id="gr" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#0a6cd6"/><stop offset="1" stop-color="#38c3ee"/></linearGradient>
</defs></svg>
<!-- Logotipo: copia literal de la cabecera de web/index.html -->
<template id="logo-tpl">__LOGO__</template>

<div id="stage">
 <canvas id="bg" width="1080" height="1920"></canvas>
 <div id="cam">
  <div class="sc" id="s_hook"></div>
  <div class="sc" id="s_icon"><div class="bgw" id="bgw"></div></div>
  <div class="sc" id="s_list"><div class="l-title" id="ltitle"></div><svg id="lline" width="1080" height="1920" style="position:absolute;left:0;top:0"></svg></div>
  <div class="sc" id="s_cards"><div id="cardbox"></div><div class="pcount" id="pcount"></div></div>
  <div class="sc" id="s_cta">
   <div id="lg2"></div>
   <div class="tag" id="tag"></div>
   <div id="ping"></div>
   <div class="wa" id="wa"><small>Escríbenos por WhatsApp</small><strong>+34 614 234 064</strong></div>
  </div>
 </div>
 <canvas id="fx" width="1080" height="1920"></canvas>
 <div id="prog"><i id="progi"></i></div>
 <div class="safe" style="top:0;height:250px"></div><div class="safe" style="top:1570px;height:350px"></div>
</div>

<script>
__HELPERS__
const S=window.SCRIPT, TOTAL=S.total, CUTS=S.cuts, SEG=S.seg, B0=S.booms[0], BEND=S.booms[S.booms.length-1];
const T=f=>f/FPS;
const easeOutBack=x=>{x=clamp(x);const c1=1.9,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
__LOGOJS__
__NET__
const grainC=grain;
const bg=$('#bg').getContext('2d'), fx=$('#fx').getContext('2d');
const netAlpha=t=>keyf(t,[[0,.5],[T(B0),1],[T(B0)+.4,.42],[T(B0)+1,.3],[T(BEND)-.2,.3],[T(BEND),.55],[T(BEND)+.3,.62],[TOTAL/FPS,.62]]);

function segInfo(t){let k=0;for(let i=0;i<SEG.length-1;i++)if(t>=T(SEG[i]))k=i;return {a:T(SEG[k]),b:T(SEG[k+1])}}
function zoomAt(t){const s=segInfo(t),u=(t-s.a)/(s.b-s.a),len=s.b-s.a;return 1+(len>3?.08:len<=.55?.05:.1)*u}
function punchAt(t){let p=0;for(const c of CUTS){const d=t-T(c.f);if(d>=0&&d<1)p=Math.max(p,c.i*.06*Math.exp(-d/.1))}return 1+p}
function shakeAt(t){let x=0,y=0;for(const c of CUTS){const d=t-T(c.f);if(d>=0&&d<.5&&c.i>=.4){const a=c.i*16*Math.exp(-d/.09);x+=a*Math.sin(d*160+c.f);y+=a*Math.cos(d*140+c.f*1.7)}}return [x,y]}

function drawBG(t,z,cover){
  const g=bg;g.setTransform(1,0,0,1,0,0);g.fillStyle='#050608';g.fillRect(0,0,W,H);
  const rg=g.createRadialGradient(CX,CY,50,CX,CY,1300);rg.addColorStop(0,'#1b1f27');rg.addColorStop(.55,'#0d1016');rg.addColorStop(1,'#050608');
  g.globalAlpha=cover?1:keyf(t,[[0,.5],[1.5,.7],[4,.9]]);g.fillStyle=rg;g.fillRect(0,0,W,H);g.globalAlpha=1;
  const tb=T(B0);
  if(!cover&&t>tb-1.8&&t<tb+1){const k=smooth(seg(t,tb-1.8,tb))*(t<tb?1:Math.exp(-(t-tb)/.4));
    const r=g.createRadialGradient(CX,CY,0,CX,CY,620);r.addColorStop(0,'rgba(56,195,238,'+(.42*k)+')');r.addColorStop(.4,'rgba(10,108,214,'+(.2*k)+')');r.addColorStop(1,'rgba(10,108,214,0)');g.fillStyle=r;g.fillRect(0,0,W,H)}
  if(cover){const r=g.createRadialGradient(CX,CY-60,0,CX,CY-60,700);r.addColorStop(0,'rgba(56,195,238,.28)');r.addColorStop(1,'rgba(10,108,214,0)');g.fillStyle=r;g.fillRect(0,0,W,H)}
  if(!cover&&t>=T(BEND)){const k=Math.exp(-(t-T(BEND))/1.6)*.5+.18;const r=g.createRadialGradient(CX,800,0,CX,800,700);r.addColorStop(0,'rgba(56,195,238,'+k+')');r.addColorStop(1,'rgba(10,108,214,0)');g.fillStyle=r;g.fillRect(0,0,W,H)}
  const A=cover?.9:netAlpha(t);
  g.setTransform(z,0,0,z,CX*(1-z),CY*(1-z));
  const pts=nodes.map(n=>{
    const u=cover?1:(n.c?ease(seg(t,.05+n.dl*.5,tb-.15+n.dl*.15)):1);
    const fa=cover?1:ease(seg(t,n.fd*.3,n.fd*.3+.4));
    const bx=lerp(n.sx,n.bx,u),by=lerp(n.sy,n.by,u),amp=lerp(2,6,u);
    return {x:bx+Math.sin(t*.8+n.ph)*amp,y:by+Math.cos(t*.7+n.ph)*amp,s:n.s,a:fa}});
  const D=105;g.lineWidth=1.6;
  for(let i=0;i<pts.length;i++){const a=pts[i];for(let j=i+1;j<pts.length;j++){const b=pts[j],dx=a.x-b.x;if(dx>D||dx<-D)continue;const d=Math.hypot(dx,a.y-b.y);if(d<D){const al=(1-d/D)*.55*Math.min(a.s,b.s)*Math.min(a.a,b.a)*A;if(al<.01)continue;g.strokeStyle='rgba(56,195,238,'+al+')';g.beginPath();g.moveTo(a.x,a.y);g.lineTo(b.x,b.y);g.stroke()}}}
  pts.forEach(p=>{const al=(.3+.5*p.s)*p.a*Math.min(1,A*1.2);g.fillStyle='rgba(255,255,255,'+al+')';g.beginPath();g.arc(p.x,p.y,2.6*p.s+.9,0,7);g.fill()});
  g.setTransform(1,0,0,1,0,0);
  g.globalAlpha=.035;g.fillStyle=g.createPattern(grainC,'repeat');g.fillRect(0,0,W,H);g.globalAlpha=1;
}
function drawFX(t){
  fx.setTransform(1,0,0,1,0,0);fx.clearRect(0,0,W,H);
  for(const c of CUTS){
    const d=t-T(c.f);if(d<0||d>1.4)continue;
    const a=c.i*Math.exp(-d/.15), cy=(c.f===B0||c.f===BEND)?CY:960;
    const r=fx.createRadialGradient(CX,cy,0,CX,cy,1250);
    r.addColorStop(0,'rgba(190,235,255,'+Math.min(1,a*.95)+')');r.addColorStop(.25,'rgba(56,195,238,'+(a*.55)+')');r.addColorStop(.7,'rgba(10,108,214,'+(a*.22)+')');r.addColorStop(1,'rgba(10,108,214,0)');
    fx.fillStyle=r;fx.fillRect(0,0,W,H);
    const sa=c.i*Math.exp(-d/.3),sw=lerp(300,1600,Math.min(1,d/.22));
    const hs=fx.createLinearGradient(CX-sw/2,0,CX+sw/2,0);hs.addColorStop(0,'rgba(56,195,238,0)');hs.addColorStop(.5,'rgba(220,245,255,'+Math.min(1,sa)+')');hs.addColorStop(1,'rgba(56,195,238,0)');
    fx.fillStyle=hs;fx.fillRect(CX-sw/2,cy-3,sw,6);
    if(c.i>=.5){const ang0=c.f*2.399;for(let k=0;k<18;k++){const an=ang0+k*Math.PI*2/18+(k%3)*.12,e=ease(d/.55),r0=120+(k%4)*50,r1=r0+520*e*(.6+.4*((k*7)%5)/4);
      const al=Math.max(0,1-d/.55)*c.i;if(al<=0)continue;fx.strokeStyle=(k%2?'rgba(220,245,255,':'rgba(56,195,238,')+al+')';fx.lineWidth=3;
      fx.beginPath();fx.moveTo(CX+Math.cos(an)*r0,cy+Math.sin(an)*r0);fx.lineTo(CX+Math.cos(an)*r1,cy+Math.sin(an)*r1);fx.stroke()}}
  }
}

__ICONS__
const SERV=[
 {t:['Páginas web','a medida'],p:'Diseño propio y animaciones, pensadas para el móvil.',w:'Web'},
 {t:['Automatizaciones','con <b>IA</b>'],p:'Respuestas por WhatsApp y correo, y tareas que se hacen solas.',w:'IA'},
 {t:['CRM','a medida'],p:'Clientes, ventas y seguimiento en un solo sitio.',w:'CRM'},
 {t:['Edición','de vídeos'],p:'Reels e historias con lo que grabas tú.',w:'Vídeo'}];
const iconScene=S.scenes.find(s=>s.type==='icon');
const s_icon=$('#s_icon'); const panels=[];
SERV.forEach((s,i)=>{
  const d=document.createElement('div');d.className='svc';d.style.display='none';
  d.innerHTML=`<svg class="ico" viewBox="0 0 400 400">${ICONS[i]}</svg><h2>${s.t.map(x=>`<span>${x.toUpperCase()}</span>`).join('')}</h2><p class="ln1">${s.p}</p>`;
  s_icon.appendChild(d);panels.push(d);
});
__CRM__
__ICONFN__
const fitW=(el,max,maxPx)=>{el.style.fontSize=max+'px';const r=document.createRange();r.selectNodeContents(el);const w=r.getBoundingClientRect().width;if(w>maxPx)el.style.fontSize=Math.floor(max*maxPx/w)+'px'};
function fitAll(){
  const sh=s_icon.style.display;s_icon.style.display='block';panels.forEach(p=>{p.style.display='block';const h=p.querySelector('h2');h.style.fontSize='122px';
    const spans=[...h.querySelectorAll('span')];spans.forEach(x=>x.style.display='inline-block');let w=Math.max(...spans.map(s=>{const r=document.createRange();r.selectNodeContents(s);return r.getBoundingClientRect().width}));
    if(w>900)h.style.fontSize=Math.floor(122*900/w)+'px';spans.forEach(x=>x.style.display='block');p.style.display='none'});s_icon.style.display=sh;
  $('#s_hook').style.display='block';hookEls.forEach(([e,size])=>fitW(e,size,920));$('#s_hook').style.display='none';
  $('#s_list').style.display='block';listScenes.forEach(sc=>{$('#ltitle').textContent=sc.title;fitW($('#ltitle'),110,900);sc._tfs=$('#ltitle').style.fontSize});$('#s_list').style.display='none';
}

/* ---------- Gancho ---------- */
const hook=S.scenes.find(s=>s.type==='hook');const hookEls=[];
(function(){const box=$('#s_hook');let tot=0;hook.lines.forEach(l=>tot+=l[1]*1.0+4);let y=900-tot/2;
  hook.lines.forEach((l,i)=>{const e=document.createElement('div');e.className='hk'+(l[2]==='sky'?' sky':'');e.textContent=l[0];e.style.top=y+'px';e.style.fontSize=l[1]+'px';box.appendChild(e);hookEls.push([e,l[1]]);y+=l[1]+4})})();
/* ---------- Lista / pasos ---------- */
const listScenes=S.scenes.filter(s=>s.type==='list'||s.type==='steps');
const listItems={};
listScenes.forEach((sc,si)=>{const big=sc.type==='steps',n=sc.items.length,sp=big?220:215,y0=big?730:690;sc._y0=y0;sc._sp=sp;sc._els=[];
  const box=document.createElement('div');box.id='lbox'+si;box.className='sc';$('#cam').insertBefore(box,$('#s_cards'));
  sc.items.forEach((t,i)=>{const e=document.createElement('div');e.className='item'+(big?' big':'');e.style.top=(y0+i*sp)+'px';e.style.display='none';
    e.innerHTML=(big?`<i>${String(i+1).padStart(2,'0')}</i>`:'')+`<div>${t}</div>`;box.appendChild(e);sc._els.push(e)});
  sc._box=box});
/* ---------- Tarjetas de proyectos ---------- */
__ART__
const cardsScene=S.scenes.find(s=>s.type==='cards');
if(cardsScene){cardsScene._els=cardsScene.items.map((pi,k)=>{const p=projects[pi],e=document.createElement('div');e.style.display='none';e.className='sc';
  e.innerHTML=`<div class="pcard" style="background:${p.bg}"><div class="bw"><div class="bar"><b></b><b></b><b></b><span class="url">${host(p.u)}</span></div><div class="pv">${p.crm?crmArt:art(p.a,p.b,pi)}<strong${p.crm?' style="color:#0e1726;text-shadow:none;left:25%"':''}>${p.h}</strong><span${p.crm?' style="color:#0a6cd6;text-shadow:none;left:25%"':''}>${p.k==='app'?'App':'Web'}</span></div></div></div><div class="pcap"><b>${p.n}</b><span>${p.t.charAt(0).toUpperCase()+p.t.slice(1)}</span></div>`;
  $('#cardbox').appendChild(e);return e})}
/* ---------- Cierre ---------- */
const ctaScene=S.scenes.find(s=>s.type==='cta');
$('#tag').textContent=ctaScene.text;
const LG2=mkLogo($('#lg2'),640);
const covHost=document.createElement('div');covHost.id='s_cover_logo';covHost.style.display='none';document.body.appendChild(covHost);
const LGC=mkLogo(covHost,1360);

function slam(el,lt,{dur=.22,from=1.7,dx=0,dy=0,glitch=1}={}){
  const p=clamp((lt+.03)/dur);const e=easeOutBack(p);
  const sc=lerp(from,1,e),ox=(1-e)*dx,oy=(1-e)*dy;
  el.style.opacity=lt<-.001?0:Math.min(1,p*4);
  el.style.transform='translate('+ox+'px,'+oy+'px) scale('+sc+')';
  el.style.filter='blur('+((1-clamp(p*1.4))*14)+'px)';
  const g=(1-p)*18*glitch;
  el.style.textShadow=g>.5?(-g)+'px 0 0 rgba(56,195,238,.85),'+g+'px 0 0 rgba(10,108,214,.85)':'none';
}
const rev=(el,p)=>{el.style.opacity=p;el.style.transform='translateY('+((1-p)*30)+'px)';el.style.filter='blur('+((1-p)*8)+'px)'};

let ready=false;
const showOnly=ids=>document.querySelectorAll('#cam > .sc').forEach(s=>s.style.display=ids.includes(s.id)?'block':'none');
function render(f){
  if(!ready){fitAll();ready=true}
  const t=T(f), zz=zoomAt(t), z=zz*punchAt(t), [sx,sy]=shakeAt(t);
  drawBG(t,zz*(1+(punchAt(t)-1)*.6),false);drawFX(t);
  $('#cam').style.transform='translate('+sx+'px,'+sy+'px) scale('+z+')';
  $('#progi').style.width=(100*f/(TOTAL-1))+'%';
  const sc=S.scenes.find(s=>f>=s.f0&&f<s.f1)||S.scenes[S.scenes.length-1];
  if(sc.type==='hook'){
    showOnly(['s_hook']);const n=hookEls.length;
    hookEls.forEach(([e],i)=>{const cf=sc.hits[i];if(f<cf){e.style.opacity=0;return}
      slam(e,(f-cf)/FPS,{dur:i===n-1?.3:.2,from:i===n-1?2.0:1.7,dx:i%2?-120:120});
      if(i<n-1&&f>=sc.hits[i+1])e.style.opacity=f>=sc.hits[n-1]?.92:.55});
  }else if(sc.type==='icon'){
    showOnly(['s_icon']);const k=sc.k,lt=t-T(sc.f0),p=panels[k];panels.forEach((q,i)=>q.style.display=i===k?'block':'none');
    const bw=$('#bgw');bw.textContent=(SERV[k].w+'  ·  ').repeat(8).toUpperCase();bw.style.transform='translateX('+(k%2?-1700+lt*520:-60-lt*520)+'px)';bw.style.opacity=ease(seg(lt,0,.2));
    const ico=p.querySelector('.ico');updateIcon(k,lt,ico);
    const ip=easeOutBack(clamp((lt+.03)/.3));ico.style.transformOrigin='50% 50%';ico.style.transform='scale('+(.5+.5*ip)+')';ico.style.opacity=Math.min(1,ip*3);
    p.querySelectorAll('h2 span').forEach((s,i)=>slam(s,lt-i*.1,{dur:.24,from:1.35,dx:i?340:-340,glitch:.7}));
    const pe=p.querySelector('p.ln1'),lp=lt-1.0;if(lp<-.001)pe.style.opacity=0;else slam(pe,lp,{dur:.25,from:1.15,dy:30,glitch:0});
  }else if(sc.type==='list'||sc.type==='steps'){
    const si=listScenes.indexOf(sc);showOnly(['s_list','lbox'+si]);
    const lt=t-T(sc.f0);const tt=$('#ltitle');tt.textContent=sc.title;tt.style.fontSize=sc._tfs;slam(tt,lt,{dur:.25,from:1.4});
    const n=sc.hits.filter(h=>f>=h).length;
    sc._els.forEach((e,i)=>{const s=f>=sc.hits[i];e.style.display=s?'block':'none';
      if(s){slam(e,(f-sc.hits[i])/FPS,{dur:.22,from:1.3,dx:-300,glitch:.6});if(i<n-1)e.style.opacity=.55}});
    // línea vertical con nodos
    const ys=sc._els.map((_,i)=>sc._y0+i*sc._sp+(sc.type==='steps'?22:30));let h='';
    if(n>1){const last=n-1,grow=ease(seg(t-T(sc.hits[last]),0,.3));h+=`<path d="M150 ${ys[0]}V${lerp(ys[last-1],ys[last],grow)}" stroke="#38c3ee" stroke-width="3" stroke-linecap="round" fill="none" opacity=".7"/>`}
    for(let i=0;i<n;i++)h+=`<circle cx="150" cy="${ys[i]}" r="16" fill="#050608" stroke="#38c3ee" stroke-width="3"/><circle cx="150" cy="${ys[i]}" r="7" fill="#38c3ee"/>`;
    $('#lline').innerHTML=h;
  }else if(sc.type==='cards'){
    showOnly(['s_cards']);const k=Math.min(sc.hits.filter(h=>f>=h).length-1,sc.items.length-1);
    sc._els.forEach((e,i)=>e.style.display=i===k?'block':'none');const e=sc._els[k];
    const lt=(f-sc.hits[k])/FPS;slam(e.querySelector('.pcard'),lt,{dur:.24,from:1.15,dx:k%2?260:-260,glitch:0});slam(e.querySelector('.pcap'),lt-.08,{dur:.24,from:1.1,dy:40,glitch:0});
    $('#pcount').textContent=String(k+1).padStart(2,'0')+' / '+String(sc.items.length).padStart(2,'0');
  }else{ // cta
    showOnly(['s_cta']);const lt=t-T(sc.f0);animLogo(LG2,t,T(sc.f0));
    slam($('#tag'),lt-.4,{dur:.25,from:1.3,glitch:.5});slam($('#wa'),lt-.8,{dur:.3,from:1.2,dy:60,glitch:0});
    const pg=$('#ping'),ph=((lt-1.1)%1.2+1.2)%1.2/1.2;pg.style.opacity=lt>1.1?(1-ph)*.8:0;
    pg.style.transform='scale('+(1+ph*.22)+','+(1+ph*.5)+')';pg.style.height=$('#wa').offsetHeight+'px';
  }
}
function renderCover(){
  if(!ready){fitAll();ready=true}
  drawBG(10,1,true);fx.clearRect(0,0,W,H);$('#cam').style.transform='none';$('#prog').style.display='none';
  showOnly(['s_hook']);hookEls.forEach(([e],i)=>{e.style.opacity=1;e.style.transform='none';e.style.filter='none';e.style.textShadow='none'});
  const lg=covHost;lg.style.cssText='position:absolute;left:0;top:0;width:1080px;height:1920px;transform:scale(.62);transform-origin:540px 1400px;z-index:5';
  document.querySelector('#cam').appendChild(lg);LGC.root.style.top='1330px';animLogo(LGC,10,0);
  LGC.st.style.strokeDashoffset=0;LGC.st.style.fillOpacity=.15;LGC.word.style.opacity=1;LGC.word.style.letterSpacing='-.02em';LGC.word.style.transform='none';
}
window.render=render;window.renderCover=renderCover;window.TOTAL=TOTAL;
const params2=new URLSearchParams(location.search);
if(params2.get('safe')==='1')document.querySelectorAll('.safe').forEach(e=>e.style.display='block');
(document.fonts?document.fonts.ready:Promise.resolve()).then(()=>{
  if(params2.has('cover'))renderCover();else render(+(params2.get('f')||0));
  window.READY=true;
});
</script>
</body>
</html>
