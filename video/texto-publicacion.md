# Texto para Instagram y TikTok

Presentamos MagIA, la agencia digital que lleva tu negocio online: webs a medida, automatizaciones con IA, CRM y edición de vídeos.
Cuéntanos qué necesitas y te enviamos un presupuesto sin compromiso. Escríbenos por WhatsApp: +34 614 234 064.

#MagIA #AgenciaDigital #DiseñoWeb #InteligenciaArtificial #CRM #EdiciónDeVídeo #NegociosOnline #MarketingDigital

---

## Archivos de esta carpeta

| Archivo | Qué es |
| --- | --- |
| `magia-presentacion.mp4` | Vídeo final 1080×1920, 30 fps, H.264 + AAC 192 kbps, 30 s |
| `portada.jpg` | Portada 1080×1920 con el logotipo y «Esto es MagIA» |
| `musica-magia.wav` | Música original sola (-14 LUFS, pico -1,5 dBFS) |
| `reel.html` | La animación (se pinta fotograma a fotograma con `render(f)`) |
| `render.js`, `cover.js` | Graban los fotogramas y la portada con Playwright |
| `musica.py` | Sintetiza la música con numpy (sin muestras externas) |

## Regenerar

```bash
python3 musica.py raw.wav                      # música cruda; luego loudnorm a -14 LUFS y limitador a -1 dBFS con ffmpeg
node render.js frames 0 899 4                  # 900 fotogramas PNG
node cover.js                                  # portada.jpg
ffmpeg -framerate 30 -i frames/%04d.png -i musica-magia.wav -c:v libx264 -preset veryfast -crf 18 \
  -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest magia-presentacion.mp4
```
