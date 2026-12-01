/**
 * MagIA · Todos los formularios de la web → una sola hoja + correo
 * Pestaña «Formularios»: una fila por envío y una columna por pregunta.
 * Origen: Chat portada · Formulario proyecto · Reserva web 777 € · Pedir presupuesto · Contacto
 * Publicar: Implementar → Gestionar implementaciones → editar → Nueva versión (la URL /exec no cambia).
 * Una sola vez: ejecuta «migrar» para copiar aquí los contactos antiguos.
 */
const CORREO = 'magiaforbusiness@gmail.com';
const HOJA_ID = '1EkX9xTD4yo-Bts_XUoaa4AcmMKIVRbFcAuOmc7ZUj8c';
const PESTANA = 'Formularios';
const COLS = [
  ['Fecha', 'fecha'], ['Origen', 'origen'], ['Prioridad', 'prioridad'], ['Nombre', 'nombre'], ['Teléfono', 'telefono'],
  ['Correo', 'email'], ['Empresa', 'empresa'], ['Qué necesita', 'necesita'], ['¿Tiene web?', 'web'], ['Su web', 'web_url'],
  ['Equipo', 'equipo'], ['Negocio', 'negocio'], ['¿Para cuándo?', 'cuando'], ['¿Encaja desde 777 €?', 'presupuesto'],
  ['Mensaje / comentario', 'comentario'], ['Página', 'pagina'], ['Estado', 'estado']
];

function hoja_() {
  const libro = SpreadsheetApp.openById(HOJA_ID);
  let h = libro.getSheetByName(PESTANA);
  if (!h) {
    h = libro.insertSheet(PESTANA, 0);
    h.appendRow(COLS.map(c => c[0]));
    h.getRange(1, 1, 1, COLS.length).setFontWeight('bold').setBackground('#0a6cd6').setFontColor('#ffffff');
    h.setFrozenRows(1);
    h.setColumnWidths(1, COLS.length, 150);
  }
  return h;
}

function origen_(p) {
  if (p.origen) return p.origen;
  if (p.form === 'proyecto') return 'Formulario proyecto';
  const m = (p.mensaje || '').toUpperCase();
  if (m.indexOf('RESERVA') === 0) return 'Reserva web 777 €';
  if (m.indexOf('PEDIR PRESUPUESTO') === 0) return 'Pedir presupuesto';
  return 'Contacto';
}

function doPost(e) {
  const p = (e && e.parameter) || {};
  if (p['bot-field']) return salida({ ok: true });            // antispam
  const d = Object.assign({}, p);
  d.fecha = new Date();
  d.origen = origen_(p);
  d.necesita = p.necesita || p.tipo || '';
  d.comentario = p.comentario || p.mensaje || '';
  d.estado = 'Nuevo';
  hoja_().appendRow(COLS.map(c => d[c[1]] || ''));
  const campos = COLS.slice(1, -1).filter(c => d[c[1]]);
  const filas = campos.map(c => c[0] + ': ' + d[c[1]]).join('\n');
  const esc = v => String(v).replace(/[&<>"]/g, m => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[m]));
  const tabla = '<table style="border-collapse:collapse;font:14px Arial,sans-serif">' + campos.map(c =>
    '<tr><td style="padding:6px 14px 6px 0;color:#667;white-space:nowrap">' + c[0] + '</td><td style="padding:6px 0;color:#111"><b>' + esc(d[c[1]]) + '</b></td></tr>').join('') + '</table>';
  const tel = String(p.telefono || '').replace(/[^0-9+]/g, '');
  const wa = tel ? 'https://wa.me/' + (tel.indexOf('+') === 0 ? tel.slice(1) : (tel.length === 9 ? '34' + tel : tel)) : '';
  const presupuesto = d.origen === 'Pedir presupuesto';
  const titulo = presupuesto ? 'Nueva solicitud de presupuesto' : 'Nuevo ' + d.origen;
  const hojaUrl = 'https://docs.google.com/spreadsheets/d/' + HOJA_ID;
  MailApp.sendEmail({
    to: CORREO,
    replyTo: p.email || CORREO,
    name: 'Web MagIA',
    subject: titulo + (d.prioridad ? ' (' + d.prioridad + ')' : '') + ' · ' + (p.nombre || p.email || 'sin nombre') + (p.empresa ? ' · ' + p.empresa : ''),
    body: titulo + '\n\n' + filas + (presupuesto ? '\n\nSiguiente paso: llamar para agendar la llamada y preparar el presupuesto.' : '') + '\n\nHoja: ' + hojaUrl,
    htmlBody: '<div style="font:14px Arial,sans-serif;color:#111"><h2 style="margin:0 0 6px;color:#0a6cd6">' + titulo + '</h2>' +
      (presupuesto ? '<p style="margin:0 0 16px">Siguiente paso: <b>contactar para agendar una llamada y preparar el presupuesto.</b></p>' : '<p></p>') + tabla +
      '<p style="margin-top:18px">' + (tel ? '<a href="tel:' + tel + '">Llamar</a> · ' : '') + (wa ? '<a href="' + wa + '?text=' + encodeURIComponent(textoWa_(d, p)) + '"><b>Enviarle WhatsApp personalizado</b></a> · ' : '') +
      (p.email ? '<a href="mailto:' + esc(p.email) + '">Responder por correo</a> · ' : '') + '<a href="' + hojaUrl + '">Abrir la hoja</a></p></div>'
  });
  if (/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(p.email || '')) {
    try { correoCliente_(d, p); } catch (err) { console.error(err); }
  }
  return salida({ ok: true });
}

/** Ejecutar una sola vez desde el editor: copia los contactos antiguos a «Formularios». */
function migrar() {
  const libro = SpreadsheetApp.openById(HOJA_ID), h = hoja_();
  libro.getSheets().forEach(s => {
    const n = s.getName();
    if (n === PESTANA || n.indexOf('Antiguo') === 0) return;
    const v = s.getDataRange().getValues();
    if (v.length < 2) return;
    const head = v[0].map(String);
    v.slice(1).forEach(r => {
      const g = k => { const i = head.indexOf(k); return i < 0 ? '' : r[i]; };
      const d = n === 'Proyectos'
        ? { fecha: g('Fecha'), origen: 'Formulario proyecto', prioridad: g('Prioridad'), nombre: g('Nombre'), telefono: g('Teléfono'), email: g('Correo'), empresa: g('Empresa'), necesita: g('Qué necesita'), web: g('¿Tiene web?'), web_url: g('Su web'), equipo: g('Equipo'), negocio: g('Negocio'), cuando: g('¿Para cuándo?'), presupuesto: g('¿Encaja desde 777 €?'), comentario: g('Comentario'), pagina: g('Página'), estado: '' }
        : { fecha: r[0], nombre: r[1], email: r[2], telefono: r[3], comentario: r[4], pagina: r[5], estado: '' };
      if (n !== 'Proyectos') d.origen = origen_({ mensaje: String(r[4] || '') });
      if (!d.nombre && !d.email) return;
      h.appendRow(COLS.map(c => d[c[1]] || ''));
    });
    s.setName('Antiguo · ' + n);
  });
  h.getRange(2, 1, Math.max(1, h.getLastRow() - 1), COLS.length).sort({ column: 1, ascending: true });
}

/* ---------- Mensajes personalizados al cliente ---------- */
const WEB = 'https://magiaforbusiness.com';
const PAGO = 'https://buy.stripe.com/8x200l8cb5bFegE3ZeaZi01';
const WA_MAGIA = 'https://wa.me/34614234064';

function tipo_(d) {
  if (d.origen === 'Pedir presupuesto') return 'presupuesto';
  if (d.origen === 'Reserva web 777 €') return 'reserva';
  return 'idea';
}

function nombre_(p) { return String(p.nombre || '').trim().split(/\s+/)[0] || ''; }
function e_(v) { return String(v == null ? '' : v).replace(/[&<>"]/g, m => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[m])); }

/** Texto de WhatsApp listo para enviar al cliente (botón en el correo interno). */
function textoWa_(d, p) {
  const n = nombre_(p), t = tipo_(d), emp = p.empresa ? ' de ' + p.empresa : '';
  const hola = '¡Hola' + (n ? ' ' + n : '') + '! Soy María, de MagIA ✨ ';
  if (t === 'reserva') return hola + 'Gracias por reservar tu web' + emp + ' por 777 €. Te escribo para agendar la reunión de definición (media hora por videollamada). ¿Qué día y hora te viene mejor esta semana?';
  if (t === 'presupuesto') return hola + 'Nos ha llegado tu solicitud de presupuesto' + (d.necesita ? ' (' + d.necesita + ')' : '') + '. ¿Cuándo te viene bien una llamada de 15 minutos para conocer tu proyecto y prepararte un presupuesto cerrado?';
  return hola + 'Gracias por contarnos tu idea' + emp + '. Me encantaría conocerla mejor: ¿cuándo te viene bien una llamada corta para ver cómo podemos ayudarte?';
}

function correoCliente_(d, p) {
  const n = nombre_(p), t = tipo_(d), emp = p.empresa ? e_(p.empresa) : '';
  let asunto, titulo, intro, pasos, boton, botonUrl, extra = '';
  if (t === 'reserva') {
    asunto = (n ? n + ', tu' : 'Tu') + ' web ya está reservada · MagIA';
    titulo = 'Tu web ya tiene fecha';
    intro = 'Gracias por confiar en MagIA' + (emp ? ' para la web de <b>' + emp + '</b>' : '') + '. Hemos recibido tu reserva de <b>web a medida por 777 €</b>' + (d.necesita && d.necesita !== 'Web a medida' ? ' (' + e_(d.necesita) + ')' : '') + '. En cuanto se confirme el pago te escribimos para <b>agendar la reunión de definición</b> y empezamos a contar los 7 días.';
    pasos = [['Días 1 y 2', 'Reunión de definición: tus clientes, servicios y objetivos.'], ['Día 3', 'Estructura y textos para que los apruebes.'], ['Días 4 a 6', 'Diseño y desarrollo a medida, primero para móvil.'], ['Día 7', 'Revisión final y publicación en tu dominio.']];
    boton = 'Escríbenos por WhatsApp'; botonUrl = WA_MAGIA;
    extra = '<p style="margin:18px 0 0;font-size:13px;color:#8d97a8">¿No llegaste a completar el pago? Puedes terminar tu reserva <a href="' + PAGO + '?prefilled_email=' + encodeURIComponent(p.email) + '" style="color:#38c3ee">aquí</a>.</p>';
  } else if (t === 'presupuesto') {
    asunto = (n ? n + ', hemos' : 'Hemos') + ' recibido tu solicitud de presupuesto · MagIA';
    titulo = 'Solicitud recibida';
    intro = 'Nos ha llegado tu solicitud de presupuesto' + (d.necesita ? ' <b>(' + e_(d.necesita) + ')</b>' : '') + (emp ? ' para <b>' + emp + '</b>' : '') + '. Nos pondremos en contacto contigo muy pronto para <b>agendar una llamada</b>, conocer tu proyecto y prepararte un <b>presupuesto cerrado</b>, sin compromiso.';
    pasos = [['1', 'Revisamos lo que necesitas.'], ['2', 'Te llamamos para agendar una llamada corta.'], ['3', 'Te enviamos un presupuesto cerrado, sin sorpresas.']];
    boton = 'Escríbenos por WhatsApp'; botonUrl = WA_MAGIA;
  } else {
    asunto = (n ? n + ', nos' : 'Nos') + ' encanta tu idea · MagIA';
    titulo = 'Hemos recibido tu idea';
    intro = 'Gracias por contarnos tu proyecto' + (emp ? ' para <b>' + emp + '</b>' : '') + '. Ya lo tenemos y lo estamos revisando. Te contactamos en <b>menos de 24 horas laborables</b> para agendar una llamada y proponerte la mejor solución: web, IA, CRM, marketing o vídeo.';
    pasos = [['1', 'Estudiamos tu idea y tu negocio.'], ['2', 'Te llamamos para conocerte y resolver dudas.'], ['3', 'Te proponemos un plan claro, con plazos y precio.']];
    boton = 'Ver cómo funciona la web en 7 días'; botonUrl = WEB + '/web';
    const resumen = [['Qué necesitas', d.necesita], ['Tu mensaje', d.comentario]].filter(x => x[1]);
    if (resumen.length) extra = '<div style="margin:22px 0 0;padding:16px 18px;border-radius:14px;background:#141820;border:1px solid #2a3140"><p style="margin:0 0 8px;font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:#38c3ee">Lo que nos has contado</p>' + resumen.map(x => '<p style="margin:4px 0;font-size:14px;color:#c9d2e0"><b style="color:#fff">' + x[0] + ':</b> ' + e_(x[1]) + '</p>').join('') + '</div>';
  }
  const lista = pasos.map(x => '<tr><td style="padding:8px 14px 8px 0;vertical-align:top;white-space:nowrap"><span style="display:inline-block;padding:4px 10px;border-radius:999px;background:#0e2a44;color:#38c3ee;font-size:12px;font-weight:700">' + x[0] + '</span></td><td style="padding:8px 0;font-size:14px;color:#c9d2e0;line-height:1.5">' + x[1] + '</td></tr>').join('');
  const html =
    '<div style="margin:0;padding:24px 10px;background:#0d1015">' +
    '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:600px;margin:0 auto;background:#1b1f27;border-radius:22px;overflow:hidden;font-family:Arial,Helvetica,sans-serif;border:1px solid #262c38">' +
    '<tr><td><a href="' + WEB + '"><img src="' + WEB + '/img/mail-hero.jpg" width="600" alt="MagIA · webs con inteligencia" style="display:block;width:100%;height:auto;border:0"></a></td></tr>' +
    '<tr><td style="padding:34px 34px 10px;color:#fff">' +
    '<p style="margin:0 0 6px;font-size:13px;letter-spacing:.12em;text-transform:uppercase;color:#38c3ee;font-family:monospace">&gt; ' + (t === 'reserva' ? 'reserva recibida' : t === 'presupuesto' ? 'solicitud de presupuesto' : 'tu idea') + '_</p>' +
    '<h1 style="margin:0 0 18px;font-size:30px;line-height:1.15;color:#fff">' + titulo + (n ? ', <span style="color:#38c3ee">' + e_(n) + '</span>' : '') + '</h1>' +
    '<p style="margin:0;font-size:16px;line-height:1.6;color:#d9e0ea">' + intro + '</p>' + extra +
    '<p style="margin:26px 0 8px;font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:#8d97a8">Qué pasa ahora</p>' +
    '<table role="presentation" cellpadding="0" cellspacing="0">' + lista + '</table>' +
    '<table role="presentation" cellpadding="0" cellspacing="0" style="margin:28px 0 8px"><tr><td style="border-radius:999px;background:#0a6cd6;background-image:linear-gradient(135deg,#38c3ee,#0a6cd6)"><a href="' + botonUrl + '" style="display:inline-block;padding:15px 28px;color:#fff;font-weight:700;font-size:15px;text-decoration:none">' + boton + ' →</a></td></tr></table>' +
    '<p style="margin:22px 0 0;font-size:15px;line-height:1.6;color:#d9e0ea">Un abrazo,<br><b style="color:#fff">María · Equipo MagIA</b></p>' +
    '</td></tr>' +
    '<tr><td style="padding:26px 34px 30px;border-top:1px solid #262c38;font-size:12px;line-height:1.7;color:#8d97a8">' +
    '<b style="color:#fff">Mag<span style="color:#38c3ee">IA</span></b> · Webs, IA, CRM, marketing y vídeo para negocios<br>' +
    '<a href="' + WA_MAGIA + '" style="color:#38c3ee;text-decoration:none">WhatsApp 614 234 064</a> · <a href="mailto:' + CORREO + '" style="color:#38c3ee;text-decoration:none">' + CORREO + '</a> · <a href="https://www.instagram.com/magiaforbusiness/" style="color:#38c3ee;text-decoration:none">@magiaforbusiness</a><br>' +
    '<a href="' + WEB + '" style="color:#8d97a8">magiaforbusiness.com</a> · Recibes este correo porque has rellenado un formulario en nuestra web.' +
    '</td></tr></table></div>';
  const texto = titulo + (n ? ', ' + n : '') + '\n\n' + intro.replace(/<[^>]+>/g, '') + '\n\nQué pasa ahora:\n' + pasos.map(x => '· ' + x[0] + ': ' + x[1]).join('\n') +
    '\n\nWhatsApp: 614 234 064 · ' + CORREO + '\n' + WEB + '\n\nUn abrazo,\nMaría · Equipo MagIA';
  MailApp.sendEmail({ to: p.email, replyTo: CORREO, name: 'MagIA', subject: asunto, body: texto, htmlBody: html });
}

/** Prueba desde el editor: envía los 3 correos de ejemplo a CORREO. */
function probarCorreos() {
  [['Reserva web 777 €', 'Web a medida'], ['Pedir presupuesto', 'Otras soluciones'], ['Formulario proyecto', 'Web con reservas online']].forEach(x => {
    correoCliente_({ origen: x[0], necesita: x[1], comentario: 'Quiero que mis clientes reserven cita desde el móvil.' }, { nombre: 'María Prueba', empresa: 'Lúa Studio', email: CORREO });
  });
}

function salida(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
