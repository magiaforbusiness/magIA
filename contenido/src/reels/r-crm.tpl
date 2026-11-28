<!-- escenas creadas por JS -->
//@@JS@@
/* Reel «CRM»: caos de notas y hojas sueltas → todo se ordena en un tablero (Nuevo / En curso / Cerrado). */
const CHAOS=[['Excel_final_v3',150,520,-8],['WhatsApp sin contestar',770,470,6],['Post-it: llamar',110,860,5],['Hoja 2 (copia)',730,820,-6],['¿Quién era?',420,1180,4],['Presupuesto?',90,1330,-5],['Notas varias',780,1230,7],['Pendiente…',430,420,-4]];
const NAMES=['Laura · web','Pedro · IA','Clínica Sol','Hotel Mar','Ana · tienda'];
const CW=300,CH=110,COLX=[70,390,710],COLY=640,SLOT=125;
const MOVES=[[98,0,1],[126,1,1],[154,0,2]];     // [fotograma, tarjeta, columna destino]
let chips=[],hook,s_board,s_chips,toast,title2,items,cta,colEls=[];
function colsAt(f){const col=[0,0,0,0,0];MOVES.forEach(([mf,c,to])=>{if(f>=mf)col[c]=to});return col}
function posOf(col,i){const rank=col.slice(0,i).filter(x=>x===col[i]).length;return [COLX[col[i]]+12,COLY+66+rank*SLOT]}
function pre(){
  s_board=scene('s_board');
  title2=mk('<div class="big2" style="top:350px;font-size:104px;line-height:1.02">Todo en<br><span style="color:#38c3ee">un solo sitio</span></div>',s_board);
  ['Nuevo','En curso','Cerrado'].forEach((n,i)=>mk(`<div class="bx abs" style="position:absolute;left:${COLX[i]}px;top:${COLY}px;width:${CW}px;height:700px;border-radius:26px;background:#12151b;border:1px solid rgba(255,255,255,.1)"><div style="padding:18px 22px;font-weight:800;font-size:26px;letter-spacing:.2em;text-transform:uppercase;color:#38c3ee">${n}</div></div>`,s_board));
  toast=mk('<div class="bx" style="position:absolute;left:150px;width:780px;top:1372px;padding:20px 28px;border-radius:22px;background:rgba(56,195,238,.16);border:2px solid #38c3ee;font-weight:700;font-size:32px;box-shadow:0 0 40px rgba(56,195,238,.35)">Aviso · Pedro espera tu respuesta</div>',s_board);
  s_chips=scene('s_chips');
  CHAOS.forEach((c,i)=>{const e=mk(`<div class="chip bx" style="position:absolute;left:0;top:0;width:${CW-24}px;height:${CH}px;border-radius:20px;overflow:hidden"><span class="a" style="position:absolute;left:0;top:0;right:0;bottom:0;display:flex;align-items:center;padding:0 22px;font-weight:700;font-size:30px;line-height:1.1;background:#e3dada;color:#14161c">${c[0]}</span><span class="b" style="position:absolute;left:0;top:0;right:0;bottom:0;display:flex;align-items:center;padding:0 22px 0 30px;font-weight:800;font-size:32px;background:#1b1f27;color:#fff;border-left:8px solid #38c3ee;opacity:0">${NAMES[i]||''}</span></div>`,s_chips);chips.push(e)});
  hook=makeHook([['¿Tus clientes',150],['están por',170],['todas partes?',150,'sky']],[0,14,28],880);
  const s3=scene('s3');
  mk('<div class="big2" style="top:360px;font-size:130px;color:#38c3ee">CRM a medida</div>',s3);
  const T3=['Clientes y consultas ordenados','Seguimiento de cada venta','Avisos para no perder ningún contacto','Sin hojas de cálculo'];
  items=T3.map((t,i)=>mk(`<div style="position:absolute;left:130px;width:830px;top:${590+i*200}px;font-weight:800;font-size:60px;line-height:1.06;letter-spacing:-.02em;padding-left:100px"><svg style="position:absolute;left:0;top:-4px" width="70" height="70" viewBox="0 0 70 70"><circle cx="35" cy="35" r="31" fill="rgba(56,195,238,.16)" stroke="#38c3ee" stroke-width="3"/><path d="M20 36l11 11 20-23" fill="none" stroke="#38c3ee" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>${t}</div>`,s3));
  cta=makeCTA('Consulta gratuita');
  hook.fit();s_board.style.display='none';
}
function sceneFn(f,t){
  const ids=[];
  if(f<224)ids.push('s_chips');
  if(f<70){ids.push('s_hook');hook.render(f)}
  if(f>=70&&f<224){ids.push('s_board')}
  if(f>=224&&f<336)ids.push('s3');
  if(f>=336){ids.push('s_cta');cta.render(f)}
  showOnly(ids);
  if(f<224){
    const col=colsAt(f);
    chips.forEach((e,i)=>{
      const [txt,cx,cy,rot]=CHAOS[i];
      const jx=Math.sin(t*3+i*1.7)*9,jy=Math.cos(t*2.4+i*1.3)*9,jr=Math.sin(t*2.2+i)*3;
      let x=cx+jx,y=cy+jy,r=rot+jr,op=1,mix=0;
      if(f<14)op=.0+ease(seg(f,0,10));
      if(i<5){
        const m=ease(seg(f,70,98)); // vuelo hacia el tablero
        // posición ordenada antes del primer movimiento
        const col0=[0,0,0,0,0],[tx0,ty0]=posOf(col0,i);
        let tx=tx0,ty=ty0;
        if(f>=98){ // movimientos: interpolar entre estados
          let prev=col0,cur=col0,mf=98;
          for(const [m_,c_,to_] of MOVES){ if(f>=m_){prev=colsAt(m_-1);cur=colsAt(m_);mf=m_} }
          const a=ease(seg(f,mf,mf+12)),[px,py]=posOf(prev,i),[qx,qy]=posOf(cur,i);tx=lerp(px,qx,a);ty=lerp(py,qy,a)}
        x=lerp(x,tx,m);y=lerp(y,ty,m);r=lerp(r,0,m);mix=m;
        if(f<14)op=ease(seg(f,0,10))*.5;else if(f<70)op=.55;else op=1;
      }else{op=f<14?ease(seg(f,0,10))*.5:(f<70?.55:1-seg(f,66,80))}
      e.style.opacity=op;e.style.transform='translate('+(x-12)+'px,'+(y-CH/2)+'px) rotate('+r+'deg)';e.style.zIndex=i;
      e.querySelector('.a').style.opacity=mix<.5?1:0;e.querySelector('.b').style.opacity=mix<.5?0:1;
    });
  }
  if(f>=70&&f<224){
    slam(title2,(f-70)/FPS,{dur:.28,from:1.4});
    const lt=f-98;toast.style.display=f>=182?'block':'none';
    if(f>=182){const p=ease(seg(f,182,196));toast.style.opacity=p;toast.style.transform='translateY('+((1-p)*-40)+'px)'}
    // check y aro al cerrar la venta (tarjeta 0 llega a «Cerrado» en 154)
    if(f>=154&&f<176){const e=chips[0];e.style.boxShadow='0 0 '+(50*(1-seg(f,154,176)))+'px rgba(56,195,238,'+(1-seg(f,154,176))+')'}else chips[0].style.boxShadow='none';
  }
  if(f>=224&&f<336){
    const hs=[224,252,280,308];
    items.forEach((e,i)=>{if(f<hs[i]){e.style.opacity=0}else slam(e,(f-hs[i])/FPS,{dur:.22,from:1.25,dx:-240,glitch:.6})});
    $('#s3 .big2').style.opacity=1;
  }
}
start(pre,sceneFn,154);
