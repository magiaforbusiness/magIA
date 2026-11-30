/**
 * MagIA · Formularios de la web → Hoja de cálculo + correo
 * - Contacto / reservas → primera pestaña de la hoja (como siempre).
 * - Formulario «Cuéntanos tu proyecto» (form=proyecto) → pestaña «Proyectos» con una columna por respuesta.
 * Publicar: Implementar → Gestionar implementaciones → editar → Nueva versión (la URL /exec no cambia).
 */
const CORREO = 'magiaforbusiness@gmail.com';
const HOJA_ID = '1EkX9xTD4yo-Bts_XUoaa4AcmMKIVRbFcAuOmc7ZUj8c';
const CAMPOS_PROYECTO = [
  ['Fecha', ''], ['Prioridad', 'prioridad'], ['Nombre', 'nombre'], ['Teléfono', 'telefono'], ['Correo', 'email'],
  ['Empresa', 'empresa'], ['Qué necesita', 'necesita'], ['¿Tiene web?', 'web'], ['Su web', 'web_url'],
  ['Equipo', 'equipo'], ['Negocio', 'negocio'], ['¿Para cuándo?', 'cuando'], ['¿Encaja desde 777 €?', 'presupuesto'],
  ['Comentario', 'comentario'], ['Página', 'pagina']
];

function doPost(e) {
  const p = (e && e.parameter) || {};
  if (p['bot-field']) return salida({ ok: true });            // antispam
  const libro = SpreadsheetApp.openById(HOJA_ID);
  if (p.form === 'proyecto') return proyecto(libro, p);
  const hoja = libro.getSheets()[0];
  hoja.appendRow([new Date(), p.nombre || '', p.email || '', p.telefono || '', p.mensaje || p.tipo || '', p.pagina || '']);
  MailApp.sendEmail({
    to: CORREO,
    replyTo: p.email || CORREO,
    subject: 'Nuevo contacto en la web: ' + (p.nombre || p.email || 'sin nombre'),
    body: 'Nombre: ' + (p.nombre || '-') + '\nCorreo: ' + (p.email || '-') + '\nTeléfono: ' + (p.telefono || '-') +
          '\n\nMensaje:\n' + (p.mensaje || p.tipo || '-') + '\n\nPágina: ' + (p.pagina || '-') +
          '\n\nGuardado en la hoja: https://docs.google.com/spreadsheets/d/' + HOJA_ID
  });
  return salida({ ok: true });
}

function proyecto(libro, p) {
  let hoja = libro.getSheetByName('Proyectos');
  if (!hoja) {
    hoja = libro.insertSheet('Proyectos');
    hoja.appendRow(CAMPOS_PROYECTO.map(c => c[0]));
    hoja.getRange(1, 1, 1, CAMPOS_PROYECTO.length).setFontWeight('bold').setBackground('#0a6cd6').setFontColor('#ffffff');
    hoja.setFrozenRows(1);
  }
  hoja.appendRow(CAMPOS_PROYECTO.map(c => c[1] ? (p[c[1]] || '') : new Date()));
  const filas = CAMPOS_PROYECTO.slice(1).map(c => c[0] + ': ' + (p[c[1]] || '-')).join('\n');
  MailApp.sendEmail({
    to: CORREO,
    replyTo: p.email || CORREO,
    subject: 'Nuevo lead (' + (p.prioridad || '-') + ') · Agendar llamada con ' + (p.nombre || p.email || 'sin nombre'),
    body: 'Nuevo formulario «Cuéntanos tu proyecto»\n\n' + filas +
          '\n\nLlamar cuanto antes.\nHoja: https://docs.google.com/spreadsheets/d/' + HOJA_ID
  });
  return salida({ ok: true });
}

function salida(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
