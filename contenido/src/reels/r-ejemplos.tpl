<!-- escenas creadas por JS -->
//@@JS@@
/* Reel «Ejemplos»: tarjetas de proyectos en 3D con cortes rápidos (una cada 32 fotogramas). */
__ART__
const ITEMS=[0,1,4,5,6,8,9,10,7],SLOT=32,F0=64;
let hook,cards,bgw,count,cta,box;
function pre(){
  hook=makeHook([['Mira lo que',170],['hemos hecho',170],['por otros',170],['negocios.',210,'sky']],[0,16,32,48],880);
  const s2=scene('s2');bgw=mk('<div class="bgw" id="bgw2"></div>',s2);
  box=mk('<div style="position:absolute;left:0;top:0;width:1080px;height:1920px;perspective:1800px"></div>',s2);
  cards=ITEMS.map(pi=>{const p=projects[pi];return mk(`<div style="position:absolute;left:0;top:0;width:1080px;height:1920px;transform-style:preserve-3d;display:none"><div class="pcard" style="background:${p.bg}"><div class="bw bx"><div class="bar"><b></b><b></b><b></b><span class="url">${host(p.u)}</span></div><div class="pv">${p.crm?crmArt:art(p.a,p.b,pi)}<strong${p.crm?' style="color:#0e1726;text-shadow:none;left:25%"':''}>${p.h}</strong><span${p.crm?' style="color:#0a6cd6;text-shadow:none;left:25%"':''}>${p.k==='app'?'App':'Web'}</span></div></div></div><div class="pcap"><b>${p.n}</b><span>${p.t.charAt(0).toUpperCase()+p.t.slice(1)}</span></div></div>`,box)});
  count=mk('<div class="pcount"></div>',s2);cta=makeCTA('El siguiente puede ser el tuyo');hook.fit();
}
function place(e,p,dir){ // p: -1 (saliendo) … 0 (en pantalla) … 1 (entrando)
  const a=Math.abs(p),side=p>0?1:-1;
  e.style.display=a>=1?'none':'block';
  e.style.opacity=1-a*a;e.style.transform=`translateX(${side*a*520}px) rotateY(${-side*a*42}deg) scale(${1+(p>0?a*.04:-a*.22)})`;
  e.style.filter=`blur(${a*8}px)`;
}
function sceneFn(f,t){
  if(f<F0){showOnly(['s_hook']);hook.render(f);return}
  if(f>=352){showOnly(['s_cta']);cta.render(f);return}
  showOnly(['s2']);const k=Math.min(ITEMS.length-1,Math.floor((f-F0)/SLOT)),lt=(f-F0-k*SLOT)/FPS;
  cards.forEach((e,i)=>{if(i===k){const p=1-ease(clamp(lt/.4));place(e,p,1)}
    else if(i===k-1){const q=clamp(lt/.4);place(e,-ease(q),-1)}else e.style.display='none'});
  const it=projects[ITEMS[k]];const w=it.crm?'CRM':(it.k==='app'?'APP':'WEB');
  const bw=$('#bgw2');bw.textContent=(w+'  ·  ').repeat(8);bw.style.transform='translateX('+(k%2?-1700+(f-F0)*14:-60-(f-F0)*14)+'px)';
  count.textContent=String(k+1).padStart(2,'0')+' / '+String(ITEMS.length).padStart(2,'0');
}
start(pre,sceneFn,130);
