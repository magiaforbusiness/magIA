/**
 * MagIA · Formulario de contacto → Hoja de cálculo + correo
 * 1. Abre la hoja «MagIA · Contactos de la web» en Google Drive.
 * 2. Extensiones → Apps Script → borra lo que haya y pega este código → Guardar.
 * 3. Implementar → Nueva implementación → Tipo: Aplicación web
 *    · Ejecutar como: Yo   · Quién tiene acceso: Cualquier usuario
 * 4. Autoriza los permisos y copia la URL que termina en /exec.
 * 5. Pega esa URL en la web (index.html y reserva.html), en la línea  const SHEET_URL='';
 */
const CORREO = 'magiaforbusiness@gmail.com';
const HOJA_ID = '1EkX9xTD4yo-Bts_XUoaa4AcmMKIVRbFcAuOmc7ZUj8c';

function doPost(e) {
  const p = (e && e.parameter) || {};
  if (p['bot-field']) return salida({ ok: true });            // antispam
  const hoja = SpreadsheetApp.openById(HOJA_ID).getSheets()[0];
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
function salida(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
