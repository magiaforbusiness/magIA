<!-- escenas creadas por JS -->
//@@JS@@
/* Reel «Automatización»: chat de madrugada. 3:07 a. m. → el cliente escribe → se responde solo → «Y tú, durmiendo». */
const hookClock={}, CK=(p)=>`<svg width="30" height="30" viewBox="0 0 24 24" style="vertical-align:-5px;margin-left:8px"><path d="M4 12.5l5 5L20 6.5" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>`;
let clk,am,line1,phone,b1,typ,b2,b3,ok,lab,lab2,p1,p2,p3,pLab,cta;
function pre(){
  const s1=scene('s1');clk=mk('<div class="clock">3:07</div>',s1);am=mk('<div class="am">A. M.</div>',s1);line1=mk('<div class="line1">Un cliente te escribe…</div>',s1);
  const s2=scene('s2');
  phone=mk(`<div class="phone bx"><div class="ph-top"><div class="st">3:07</div><div class="av">C</div><div class="nm">Cliente<small>en línea</small></div></div><div class="chat" id="chat"></div></div>`,s2);
  const chat=$('#chat');
  b1=mk('<div class="bub in" style="top:40px;font-size:36px">Hola, ¿tenéis cita el jueves por la tarde?</div>',chat);
  typ=mk('<div class="bub out" style="top:240px"><div class="dots"><i></i><i></i><i></i></div></div>',chat);
  b2=mk('<div class="bub out" style="top:240px;font-size:36px">¡Hola! Sí, tenemos hueco el jueves. ¿A qué hora te viene mejor?</div>',chat);
  b3=mk('<div class="bub in" style="top:470px;font-size:36px">A las 5, gracias.</div>',chat);
  ok=mk(`<div class="abs" style="position:absolute;left:0;right:0;top:660px;text-align:center"><span class="chip-ok" style="position:static;transform:none;display:inline-block">Cita reservada${CK()}</span></div>`,chat);
  lab=mk('<div class="sticker" style="top:1402px">Respuesta automática</div>',s2);
  lab2=mk('<div class="sticker" style="top:1462px;font-size:26px;letter-spacing:.1em;color:#c2c2c2;font-weight:600;text-transform:none">Ejemplo de conversación</div>',s2);
  const s3=scene('s3');
  p1=mk('<div class="big2" style="top:520px;font-size:250px">Y tú,</div>',s3);p2=mk('<div class="big2" style="top:790px;font-size:200px;color:#38c3ee">durmiendo.</div>',s3);
  p3=mk('<div class="sub2" style="top:1090px">Tu cliente recibe respuesta y tú descansas. Por WhatsApp y por correo.</div>',s3);
  pLab=mk('<div class="sticker" style="top:1300px">Automatizaciones con <b style="color:#fff">IA</b></div>',s3);
  cta=makeCTA('Cuéntanos tu caso, sin compromiso');
  s3.style.display='block';fitW(p2,200,940);s3.style.display='none';
}
const hid=e=>e.style.opacity=0;
function sceneFn(f,t){
  if(f<80){showOnly(['s1']);
    slam(clk,f/FPS,{dur:.3,from:1.45,glitch:1});slam(am,(f-6)/FPS,{dur:.25,from:1.3,glitch:.5});
    if(f<40)hid(line1);else slam(line1,(f-40)/FPS,{dur:.25,from:1.2,dy:30,glitch:.4});
  }else if(f<260){showOnly(['s2']);const lt=(f-80)/FPS;
    const pp=ease(seg(lt,0,.4));phone.style.transform='translateY('+((1-pp)*260)+'px) scale('+(.94+.06*pp)+')';phone.style.opacity=Math.min(1,pp*3);
    const sh=(e,cf,o)=>f<cf?hid(e):slam(e,(f-cf)/FPS,o||{dur:.22,from:1.12,dy:40,glitch:0});
    sh(b1,100);
    const showTyp=f>=130&&f<160;typ.style.opacity=showTyp?1:0;typ.style.transform='none';typ.style.filter='none';
    [...typ.querySelectorAll('i')].forEach((d,i)=>d.style.transform='translateY('+(-9*Math.max(0,Math.sin(f*.55-i*.9)))+'px)');
    sh(b2,160);sh(b3,190);sh(ok,220,{dur:.28,from:1.25,dy:30,glitch:0});
    sh(lab,160,{dur:.25,from:1.3,glitch:.5});sh(lab2,172,{dur:.25,from:1.1,dy:20,glitch:0});
  }else if(f<340){showOnly(['s3']);
    slam(p1,(f-260)/FPS,{dur:.28,from:1.6,dx:-160});slam(p2,(f-266)/FPS,{dur:.28,from:1.5,dx:160});
    if(f<300){hid(p3);hid(pLab)}else{slam(p3,(f-300)/FPS,{dur:.25,from:1.15,dy:30,glitch:0});slam(pLab,(f-306)/FPS,{dur:.25,from:1.3,glitch:.4})}
  }else{showOnly(['s_cta']);cta.render(f)}
}
start(pre,sceneFn,200);
