const FPS=30, W=1080, H=1920, CX=540, CY=880;
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const seg=(t,a,b)=>clamp((t-a)/(b-a));
const ease=x=>1-Math.pow(1-clamp(x),3);
const smooth=x=>{x=clamp(x);return x*x*(3-2*x)};
const lerp=(a,b,u)=>a+(b-a)*u;
const keyf=(t,k)=>{if(t<=k[0][0])return k[0][1];for(let i=1;i<k.length;i++)if(t<=k[i][0])return lerp(k[i-1][1],k[i][1],(t-k[i-1][0])/(k[i][0]-k[i-1][0]));return k[k.length-1][1]};
const $=s=>document.querySelector(s);
const params=new URLSearchParams(location.search);


const S=window.REEL, TOTAL=S.total, CUTS=S.cuts, SEG=S.seg, B0=S.b0, BEND=S.cta;
const T=f=>f/FPS;
const easeOutBack=x=>{x=clamp(x);const c1=1.9,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};

/* ---------- Logotipos ---------- */
function mkLogo(host,top){
  host.innerHTML='<div class="logo" style="top:'+top+'px">'+$('#logo-tpl').innerHTML+'<span>Mag<b>IA</b></span></div>';
  const d=host.firstChild;
  return {root:d,st:d.querySelector('.st'),nd:[...d.querySelectorAll('.nd')],ln:d.querySelector('.ln'),word:d.querySelector('span'),mark:d.querySelector('.mark')};
}
const NDLAY=[0,.6,1.2,1.8];
function animLogo(L,t,t0){ // t0 = instante en que se revela
  const lt=t-t0;
  const dr=ease(seg(lt,0,.85));
  L.st.style.strokeDashoffset=140*(1-dr);
  L.st.style.fillOpacity=.15*dr;
  L.nd.forEach((n,i)=>{
    const a=ease(seg(lt,.15+i*.06,.5+i*.06));
    let u=((t-NDLAY[i])%2.4+2.4)%2.4/2.4, v=u<.5?smooth(u/.5):1-smooth((u-.5)/.5);
    if(t<NDLAY[i])v=0;
    n.style.transform='scale('+(a*(1+.5*v))+')';
    n.style.fill=v>.5?'#38c3ee':'#fff';
  });
  L.ln.style.opacity=ease(seg(lt,.1,.6));
  const w=ease(seg(lt,.1,.8));
  L.word.style.opacity=w;
  L.word.style.letterSpacing=lerp(.16,-.02,w)+'em';
  L.word.style.transform='translateX('+((1-w)*-30)+'px)';
  L.mark.style.filter='drop-shadow(0 0 '+(14+22*Math.exp(-lt/.5))+'px rgba(56,195,238,'+(.35+.5*Math.exp(-lt/.5))+'))';
}



const nodes=[];
(function(){
  const R=430;
  const star=(cx,cy,R)=>{const ri=R*.26,t=[];for(let i=0;i<8;i++){const a=i*Math.PI/4-Math.PI/2,rr=i%2?ri:R;t.push([cx+Math.cos(a)*rr,cy+Math.sin(a)*rr])}return t};
  const inPoly=(x,y,t)=>{let c=false;for(let i=0,j=7;i<8;j=i++){const [xi,yi]=t[i],[xj,yj]=t[j];if(((yi>y)!==(yj>y))&&(x<(xj-xi)*(y-yi)/(yj-yi)+xi))c=!c}return c};
  const t=star(CX,CY,R);let s=11;const rnd=()=>(s=s*16807%2147483647)/2147483647;
  for(let i=0;i<8;i++){const p=t[i],q=t[(i+1)%8];for(let k=0;k<9;k++){const f=k/9;nodes.push({bx:p[0]+(q[0]-p[0])*f,by:p[1]+(q[1]-p[1])*f,s:1,c:1})}}
  let g=0;while(nodes.length<230&&g++<40000){const x=rnd()*W,y=rnd()*H;if(inPoly(x,y,t))nodes.push({bx:x,by:y,s:1,c:1})}
  for(let i=0;i<70;i++)nodes.push({bx:rnd()*W,by:rnd()*H,s:.5,c:0});
  nodes.forEach((n,i)=>{n.ph=i*1.7;n.sx=rnd()*W;n.sy=rnd()*H;n.dl=rnd()*.8;n.fd=rnd()*1.0});
})();
// grano estático para evitar bandas en los degradados oscuros
const grain=document.createElement('canvas');grain.width=grain.height=256;
(function(){const g=grain.getContext('2d'),im=g.createImageData(256,256);let s=5;for(let i=0;i<im.data.length;i+=4){s=s*16807%2147483647;const v=(s%7)*8;im.data[i]=im.data[i+1]=im.data[i+2]=v;im.data[i+3]=255}g.putImageData(im,0,0)})();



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



/* ---------- Utilidades comunes de los reels ---------- */
const cam=$('#cam');
const showOnly=ids=>document.querySelectorAll('#cam > .sc').forEach(s=>s.style.display=ids.includes(s.id)?'block':'none');
const fitW=(el,max,px)=>{el.style.fontSize=max+'px';const r=document.createRange();r.selectNodeContents(el);const w=r.getBoundingClientRect().width;if(w>px)el.style.fontSize=Math.floor(max*px/w)+'px'};
const mk=(html,parent)=>{const d=document.createElement('div');d.innerHTML=html.trim();const e=d.firstElementChild;if(parent)parent.appendChild(e);return e};
const scene=id=>{const d=document.createElement('div');d.className='sc';d.id=id;cam.appendChild(d);return d};
function makeHook(lines,hits,cy){
  const box=scene('s_hook'),els=[];let tot=0;lines.forEach(l=>tot+=l[1]+4);let y=cy-tot/2;
  lines.forEach(l=>{const e=mk(`<div class="hk${l[2]==='sky'?' sky':''}" style="top:${y}px;font-size:${l[1]}px"></div>`,box);e.textContent=l[0];els.push([e,l[1]]);y+=l[1]+4});
  return {box,fit(){box.style.display='block';els.forEach(([e,s])=>fitW(e,s,920));box.style.display='none'},
    render(f){const n=els.length;els.forEach(([e],i)=>{const cf=hits[i];if(f<cf){e.style.opacity=0;return}
      slam(e,(f-cf)/FPS,{dur:i===n-1?.3:.2,from:i===n-1?2.0:1.7,dx:i%2?-120:120});
      if(i<n-1&&f>=hits[i+1])e.style.opacity=f>=hits[n-1]?.92:.55})}};
}
function makeCTA(text){
  const box=scene('s_cta');box.innerHTML='<div id="lg2"></div><div class="tag" id="tag"></div><div id="ping"></div><div class="wa" id="wa"><small>Escríbenos por WhatsApp</small><strong>+34 614 234 064</strong></div>';
  $('#tag').textContent=text;const LG=mkLogo($('#lg2'),640);
  return {box,render(f){const lt=T(f)-T(S.cta);animLogo(LG,T(f),T(S.cta));
    slam($('#tag'),lt-.4,{dur:.25,from:1.3,glitch:.5});slam($('#wa'),lt-.8,{dur:.3,from:1.2,dy:60,glitch:0});
    const pg=$('#ping'),ph=((lt-1.1)%1.2+1.2)%1.2/1.2;pg.style.opacity=lt>1.1?(1-ph)*.8:0;
    pg.style.transform='scale('+(1+ph*.22)+','+(1+ph*.5)+')';pg.style.height=$('#wa').offsetHeight+'px'}};
}
let _ready=false,_pre=null,_scene=null;
function renderFrame(f){
  if(!_ready){_pre&&_pre();_ready=true}
  const t=T(f), zz=zoomAt(t), z=zz*punchAt(t), [sx,sy]=shakeAt(t);
  drawBG(t,zz*(1+(punchAt(t)-1)*.6),false);drawFX(t);
  cam.style.transform='translate('+sx+'px,'+sy+'px) scale('+z+')';
  $('#progi').style.width=(100*f/(TOTAL-1))+'%';
  _scene(f,t);
}
function start(preFn,sceneFn,coverFrame){
  _pre=preFn;_scene=sceneFn;window.render=renderFrame;window.TOTAL=TOTAL;
  window.renderCover=()=>{if(!_ready){_pre&&_pre();_ready=true}
    drawBG(T(coverFrame),1,true);fx.clearRect(0,0,W,H);cam.style.transform='none';$('#prog').style.display='none';_scene(coverFrame,T(coverFrame))};
  const P=new URLSearchParams(location.search);if(P.get('safe')==='1')document.querySelectorAll('.safe').forEach(e=>e.style.display='block');
  (document.fonts?document.fonts.ready:Promise.resolve()).then(()=>{renderFrame(+(P.get('f')||0));window.READY=true});
}
