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
  const filas = COLS.slice(1, -1).filter(c => d[c[1]]).map(c => c[0] + ': ' + d[c[1]]).join('\n');
  MailApp.sendEmail({
    to: CORREO,
    replyTo: p.email || CORREO,
    subject: 'Nuevo ' + d.origen + (d.prioridad ? ' (' + d.prioridad + ')' : '') + ' · ' + (p.nombre || p.email || 'sin nombre'),
    body: filas + '\n\nHoja: https://docs.google.com/spreadsheets/d/' + HOJA_ID
  });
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

function salida(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
