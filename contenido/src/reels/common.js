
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
