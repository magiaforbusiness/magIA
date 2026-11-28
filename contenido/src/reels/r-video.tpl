<!-- escenas creadas por JS -->
//@@JS@@
/* Reel «Vídeo»: edición en línea de tiempo (se cortan los tiempos muertos) + subtítulos grandes al estilo reel. */
let hook,prev,sticker,tl,segs,razor,capEl,s3b,bars,cta,s3Lines;
const SEGS=[['c',160],['g',90],['c',140],['g',120],['c',120],['g',70],['c',130]];   // c = clip, g = tiempo muerto
const CUTF=[96,108,120],TLW=860;
function pre(){
  hook=makeHook([['Tienes vídeos',160],['grabados',200],['que nunca',200],['subes.',230,'sky']],[0,12,24,36],880);
  const s2=scene('s2');
  sticker=mk('<div class="sticker" style="top:330px;font-size:44px">Tu vídeo en bruto</div>',s2);
  prev=mk(`<div class="bx" style="position:absolute;left:320px;top:410px;width:440px;height:740px;border-radius:50px;border:5px solid rgba(255,255,255,.3);background:linear-gradient(160deg,#10264a,#0a6cd6 60%,#38c3ee);overflow:hidden;box-shadow:0 30px 100px rgba(0,0,0,.55)"><div id="pv" style="position:absolute;inset:0"></div><div style="position:absolute;left:28px;top:26px;font-weight:800;font-size:24px;letter-spacing:.12em;display:flex;align-items:center;gap:10px"><i id="rec" style="width:16px;height:16px;border-radius:50%;background:#ff4d4d;display:block"></i>REC</div><div id="cap" style="position:absolute;left:0;right:0;bottom:90px;text-align:center"></div></div>`,s2);
  const pv=$('#pv');pv.innerHTML='<div id="sun" style="position:absolute;width:210px;height:210px;border-radius:50%;background:radial-gradient(circle,#fff,#38c3ee 60%,rgba(56,195,238,0) 72%)"></div><div id="bar1" style="position:absolute;left:0;right:0;bottom:0;height:260px;background:linear-gradient(0deg,#050608,rgba(5,6,8,0))"></div>';
  capEl=$('#cap');
  tl=mk(`<div class="bx" style="position:absolute;left:70px;top:1190px;width:940px;height:250px;border-radius:26px;background:#12151b;border:1px solid rgba(255,255,255,.1)"><div style="position:absolute;left:34px;top:18px;font-weight:800;font-size:24px;letter-spacing:.2em;color:#38c3ee;text-transform:uppercase">Línea de tiempo</div><div id="track" style="position:absolute;left:40px;top:92px;width:${TLW}px;height:100px"></div><div id="razor" style="position:absolute;top:70px;width:4px;height:150px;background:#fff;box-shadow:0 0 18px #38c3ee;opacity:0"></div></div>`,s2);
  const tr=$('#track');segs=SEGS.map(([k,w])=>mk(k==='c'?`<div class="seg" style="position:absolute;top:0;height:100px;border-radius:14px;background:linear-gradient(135deg,#0a6cd6,#38c3ee);box-shadow:0 0 24px rgba(56,195,238,.35)"></div>`:`<div class="seg" style="position:absolute;top:0;height:100px;border-radius:14px;border:3px dashed rgba(255,255,255,.3);background:repeating-linear-gradient(45deg,rgba(255,255,255,.07) 0 10px,transparent 10px 20px)"></div>`,tr));
  razor=$('#razor');
  const s3=scene('s3');
  const L3=[['Cortamos','lo que sobra'],['Subtítulos','que se leen'],['Ritmo','y sonido'],['Listo para','tus redes'],['Listo para','subir']];
  s3Lines=L3.map((l,i)=>mk(`<div style="position:absolute;left:0;top:0;width:1080px;height:100%"><div class="big2" style="top:500px;font-size:150px">${l[0]}</div><div class="big2" style="top:690px;font-size:150px"><span style="display:inline-block;padding:6px 34px;border-radius:24px;background:#38c3ee;color:#050608;transform:rotate(${i%2?1.5:-1.5}deg)">${l[1]}</span></div></div>`,s3));
  s3.style.display='block';s3Lines.forEach(e=>e.querySelectorAll('.big2').forEach(b=>fitW(b,150,900)));s3.style.display='none';
  bars=mk(`<div style="position:absolute;left:140px;top:1180px;width:800px;height:200px;display:flex;align-items:center;gap:10px">${Array.from({length:30},()=>'<i style="display:block;flex:1;border-radius:6px;background:#38c3ee;box-shadow:0 0 14px rgba(56,195,238,.6)"></i>').join('')}</div>`,s3);
  cta=makeCTA('Cuéntanos tu caso, sin compromiso');hook.fit();
}
// ancho de cada segmento en el instante f: los tiempos muertos se cierran en cada corte y luego todo se reescala
function layout(f){
  const w=SEGS.map(([k,w0],i)=>{if(k==='g'){const cf=CUTF[(i-1)/2];return w0*(1-ease(seg(f,cf,cf+12)))}return w0});
  const sum=w.reduce((a,b)=>a+b,0),sc=lerp(1,TLW/sum*1,ease(seg(f,132,156)));
  let x=0;segs.forEach((e,i)=>{const ww=w[i]*sc;e.style.left=x+'px';e.style.width=Math.max(0,ww)+'px';e.style.opacity=ww<2?0:1;x+=ww});
}
const capText=['SUBTÍTULOS','QUE SE LEEN','BIEN GRANDES'];
function sceneFn(f,t){
  if(f<72){showOnly(['s_hook']);hook.render(f);return}
  if(f>=336){showOnly(['s_cta']);cta.render(f);return}
  if(f>=216){showOnly(['s3']);
    const hs=[216,240,264,288,312];let k=0;hs.forEach((h,i)=>{if(f>=h)k=i});
    s3Lines.forEach((e,i)=>e.style.display=i===k?'block':'none');
    const lt=(f-hs[k])/FPS;const bs=s3Lines[k].querySelectorAll('.big2');slam(bs[0],lt,{dur:.22,from:1.5,dx:-200});slam(bs[1],lt-.05,{dur:.22,from:1.5,dx:200});
    const pulse=Math.exp(-(((f-72)%12)/4));[...bars.children].forEach((b,i)=>{const h=30+120*Math.abs(Math.sin(i*.9+f*.35))*(.35+.65*pulse);b.style.height=h+'px'});
    return}
  showOnly(['s2']);const lt=(f-72)/FPS;
  slam(sticker,lt,{dur:.22,from:1.3,glitch:.4});sticker.textContent=f<156?'Tu vídeo en bruto':'Con un buen montaje';
  const pp=easeOutBack(seg(lt,0,.4));prev.style.opacity=Math.min(1,pp*3);prev.style.transform='scale('+lerp(1.2,1,pp)+')';
  $('#rec').style.opacity=f<156?(Math.floor(f/8)%2?1:.2):0;
  const sun=$('#sun');sun.style.left=(40+((f*2.4)%300))+'px';sun.style.top=(150+Math.sin(f*.12)*70)+'px';
  layout(f);
  razor.style.opacity=0;CUTF.forEach((cf,i)=>{const p=seg(f,cf-4,cf+12);if(p>0&&p<1){razor.style.opacity=1;
    let gx=0;for(let j=0;j<SEGS.length;j++){if(SEGS[j][0]==='g'&&(j-1)/2===i){gx=parseFloat(segs[j].style.left)+parseFloat(segs[j].style.width)/2;break}}
    razor.style.left=(40+gx-2)+'px';razor.style.transform='translateY('+((1-Math.min(1,p*3))*-60)+'px)'}});
  // subtítulos dentro del reel
  capEl.innerHTML='';if(f>=156){const ci=Math.min(2,Math.floor((f-156)/22));const e=mk(`<span style="display:inline-block;padding:6px 26px;border-radius:16px;background:#38c3ee;color:#050608;font-weight:900;font-size:56px;letter-spacing:-.02em;transform:rotate(-2deg)">${capText[ci]}</span>`,capEl);slam(e,((f-156)%22)/FPS,{dur:.18,from:1.4,glitch:0})}
}
start(pre,sceneFn,200);
