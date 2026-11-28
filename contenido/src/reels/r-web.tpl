<!-- escenas creadas por JS -->
//@@JS@@
/* Reel «Web»: una web que se construye en directo en el navegador, luego pasa a móvil y se prepara para Google. */
let hook,win,bar,page,mob,srch,chip,chipTxt,cur,rip,cta,navs,words,btn,orb,cards,sec2,desk;
const CHIPS=[[105,'Una web con tu sello'],[165,'Que se mueve y sorprende'],[225,'Que se ve genial en el móvil'],[285,'Preparada para Google']];
const star='M0 -16L4 -4 16 0 4 4 0 16-4 4-16 0-4-4Z';
function pre(){
  hook=makeHook([['Tu cliente',190],['te busca',190],['desde el móvil…',150],['¿Qué encuentra?',150,'sky']],[0,15,30,45],880);
  const s2=scene('s2');
  win=mk(`<div class="bx" style="position:absolute;left:90px;top:360px;width:900px;height:980px;border-radius:30px;background:#0b0d12;border:1px solid rgba(255,255,255,.14);box-shadow:0 40px 120px rgba(0,0,0,.55),0 0 90px rgba(56,195,238,.16);overflow:hidden"></div>`,s2);
  bar=mk(`<div style="position:absolute;left:0;top:0;right:0;height:76px;background:#1b1d22;display:flex;align-items:center;gap:12px;padding:0 26px"><b style="width:17px;height:17px;border-radius:50%;background:#ff5f57"></b><b style="width:17px;height:17px;border-radius:50%;background:#febc2e"></b><b style="width:17px;height:17px;border-radius:50%;background:#28c840"></b><span id="url" style="margin-left:18px;flex:1;height:40px;border-radius:20px;background:#2c2f36;color:#a3a3ab;font-size:24px;font-weight:500;line-height:40px;padding:0 22px;white-space:nowrap;overflow:hidden"></span></div>`,win);
  desk=mk('<div style="position:absolute;left:0;top:76px;width:900px;height:904px;overflow:hidden"></div>',win);
  page=mk('<div style="position:absolute;left:0;top:0;width:900px;height:1500px"></div>',desk);
  navs=mk(`<div style="position:absolute;left:44px;top:30px;right:44px;height:60px"><div style="position:absolute;left:0;top:0;width:60px;height:60px;border-radius:16px;background:linear-gradient(135deg,#0a6cd6,#38c3ee)"></div>${[0,1,2].map(i=>`<div style="position:absolute;right:${i*100}px;top:24px;width:70px;height:10px;border-radius:5px;background:#3a4150"></div>`).join('')}</div>`,page);
  words=['Tu marca,','en otro','nivel'].map((w,i)=>mk(`<div style="position:absolute;left:44px;top:${150+i*104}px;font-weight:900;font-size:96px;letter-spacing:-.03em;line-height:1;color:${i===2?'#38c3ee':'#fff'}">${w}</div>`,page));
  btn=mk('<div style="position:absolute;left:44px;top:500px;padding:22px 50px;border-radius:999px;background:linear-gradient(135deg,#0a6cd6,#38c3ee);font-weight:800;font-size:34px;color:#fff">Empezar</div>',page);
  orb=mk(`<svg style="position:absolute;left:470px;top:150px" width="380" height="380" viewBox="-190 -190 380 380"><circle r="150" fill="url(#gr)" opacity=".9"/><circle r="178" fill="none" stroke="#38c3ee" stroke-width="3" stroke-dasharray="6 16" id="ring"/><path d="${star}" transform="scale(6)" fill="#fff" opacity=".95"/></svg>`,page);
  cards=[0,1,2].map(i=>mk(`<div style="position:absolute;left:${44+i*272}px;top:640px;width:252px;height:170px;border-radius:22px;background:#171b23;border:1px solid rgba(255,255,255,.1)"><div style="margin:22px;width:60px;height:60px;border-radius:16px;background:rgba(56,195,238,${.3+i*.15})"></div><div style="margin:0 22px;height:10px;border-radius:5px;background:#3a4150;width:70%"></div><div style="margin:12px 22px;height:10px;border-radius:5px;background:#2a2f3a;width:45%"></div></div>`,page));
  sec2=mk(`<div style="position:absolute;left:44px;top:920px;width:812px"><div style="font-weight:900;font-size:60px;letter-spacing:-.02em;margin-bottom:26px">Portfolio</div><div style="display:grid;grid-template-columns:repeat(3,1fr);gap:20px">${[0,40,-40,80,120,200].map(h=>`<div style="height:230px;border-radius:20px;background:linear-gradient(135deg,#0a6cd6,#38c3ee);filter:hue-rotate(${h}deg)"></div>`).join('')}</div></div>`,page);
  cur=mk('<svg style="position:absolute;left:0;top:0;filter:drop-shadow(0 4px 8px rgba(0,0,0,.5))" width="44" height="52" viewBox="0 0 29 38"><path d="M0 0V32L9 24 15 38 23 34 17 21 29 21Z" fill="#fff" stroke="#050608" stroke-width="2" stroke-linejoin="round"/></svg>',desk);
  rip=mk('<div style="position:absolute;left:0;top:0;width:10px;height:10px;border-radius:50%;border:4px solid #38c3ee"></div>',desk);
  mob=mk(`<div style="position:absolute;left:0;top:76px;right:0;bottom:0;overflow:hidden;opacity:0"><div style="position:absolute;left:34px;top:30px;width:46px;height:46px;border-radius:13px;background:linear-gradient(135deg,#0a6cd6,#38c3ee)"></div><div style="position:absolute;right:34px;top:36px;width:44px;height:8px;border-radius:4px;background:#8e95a3;box-shadow:0 14px 0 #8e95a3,0 28px 0 #8e95a3"></div><div style="position:absolute;left:34px;top:130px;font-weight:900;font-size:74px;letter-spacing:-.03em;line-height:1.02">Tu marca,<br>en otro<br><span style="color:#38c3ee">nivel</span></div><div style="position:absolute;left:34px;top:420px;padding:16px 38px;border-radius:999px;background:linear-gradient(135deg,#0a6cd6,#38c3ee);font-weight:800;font-size:28px">Empezar</div><div style="position:absolute;left:34px;top:530px;width:432px;height:300px;border-radius:26px;background:linear-gradient(135deg,#0a6cd6,#38c3ee)"></div></div>`,win);
  srch=mk(`<div style="position:absolute;left:0;top:76px;right:0;bottom:0;opacity:0"><svg style="position:absolute;left:150px;top:90px" width="200" height="200" viewBox="0 0 24 24"><circle cx="10" cy="10" r="6.5" fill="none" stroke="#38c3ee" stroke-width="2.4"/><path d="M15 15l6 6" stroke="#38c3ee" stroke-width="2.6" stroke-linecap="round"/></svg>${['SEO técnico inicial','Pensada para el móvil','Formulario conectado'].map((t,i)=>`<div class="sr" style="position:absolute;left:34px;width:432px;top:${340+i*150}px;font-weight:800;font-size:36px;line-height:1.1;padding-left:76px"><svg style="position:absolute;left:0;top:-4px" width="54" height="54" viewBox="0 0 70 70"><circle cx="35" cy="35" r="31" fill="rgba(56,195,238,.16)" stroke="#38c3ee" stroke-width="3"/><path d="M20 36l11 11 20-23" fill="none" stroke="#38c3ee" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>${t}</div>`).join('')}</div>`,win);
  chip=mk('<div style="position:absolute;left:0;width:1080px;top:1395px;text-align:center"><span id="chipt" style="display:inline-block;padding:20px 46px;border-radius:999px;border:2px solid #38c3ee;background:rgba(10,108,214,.22);font-weight:800;font-size:48px;letter-spacing:-.01em;box-shadow:0 0 50px rgba(56,195,238,.3)"></span></div>',s2);
  cta=makeCTA('Cuéntanos tu caso, sin compromiso');hook.fit();
}
const pop=(e,f,cf,o)=>f<cf?(e.style.opacity=0):slam(e,(f-cf)/FPS,o||{dur:.22,from:1.2,dy:30,glitch:0});
function sceneFn(f,t){
  if(f<75){showOnly(['s_hook']);hook.render(f);return}
  if(f>=330){showOnly(['s_cta']);cta.render(f);return}
  showOnly(['s2']);const lt=(f-75)/FPS;
  // ventana: entra con golpe y se estrecha al pasar a móvil
  const wp=easeOutBack(seg(lt,0,.4));
  const mw=ease(seg(f,225,255));const w=lerp(900,500,mw),left=lerp(90,290,mw);
  win.style.left=left+'px';win.style.width=w+'px';win.style.borderRadius=lerp(30,70,mw)+'px';
  win.style.opacity=Math.min(1,wp*3);win.style.transform='scale('+lerp(1.25,1,wp)+')';win.style.transformOrigin='50% 40%';
  $('#url').textContent=('tunegocio.com'.slice(0,Math.max(0,Math.floor((f-78)/2.2))));
  bar.style.display='flex';
  const dk=1-ease(seg(f,225,240));desk.style.opacity=dk;mob.style.opacity=ease(seg(f,238,252))*(1-ease(seg(f,285,297)));
  // construcción por fases
  navs.style.opacity=ease(seg(f,88,100));navs.style.transform='translateY('+((1-ease(seg(f,88,100)))*-30)+'px)';
  words.forEach((e,i)=>pop(e,f,105+i*8));
  pop(btn,f,140,{dur:.25,from:1.3,glitch:0});pop(orb,f,150,{dur:.3,from:1.3,glitch:0});
  $('#ring').setAttribute('transform','rotate('+(f*3)+')');
  cards.forEach((c,i)=>{const p=ease(seg(f,168+i*7,184+i*7));c.style.opacity=p;c.style.transform='translateY('+((1-p)*80)+'px) translateY('+(Math.sin(f*.2+i*2)*(f>=165?4:0))+'px)'});
  // cursor y clic
  const cu=smooth(seg(f,150,172));cur.style.opacity=ease(seg(f,148,155))*(1-seg(f,196,204));cur.style.transform='translate('+lerp(780,150,cu)+'px,'+lerp(700,540,cu)+'px)';
  const rp=seg(f,174,192);rip.style.opacity=rp>0&&rp<1?1-rp:0;rip.style.transform='translate('+(150+90-rp*60)+'px,'+(540-rp*60)+'px) scale('+(1+rp*10)+')';
  // scroll
  const sc=smooth(seg(f,195,232));page.style.transform='translateY('+(-560*sc)+'px)';
  sec2.style.opacity=ease(seg(f,198,215));
  // búsqueda / lista final
  const sr=ease(seg(f,288,300));srch.style.opacity=sr;srch.querySelectorAll('.sr').forEach((e,i)=>{const p=ease(seg(f,296+i*9,310+i*9));e.style.opacity=p;e.style.transform='translateX('+((1-p)*-60)+'px)'});
  // chips
  let c=null;CHIPS.forEach(([cf,txt])=>{if(f>=cf)c=[cf,txt]});
  const ch=$('#chipt');if(!c)ch.style.opacity=0;else{ch.textContent=c[1];slam(ch,(f-c[0])/FPS,{dur:.22,from:1.35,dy:30,glitch:.5})}
}
start(pre,sceneFn,200);
