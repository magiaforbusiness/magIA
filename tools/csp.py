#!/usr/bin/env python3
"""Genera web/_headers (cabeceras de seguridad para Mozilla Observatory).
Calcula el hash SHA-256 de cada <script> en línea de las páginas para permitirlo en la CSP
sin usar 'unsafe-inline'. EJECUTAR SIEMPRE tras editar cualquier <script> de web/*.html:
    python3 tools/csp.py
"""
import base64, glob, hashlib, os, re
WEB = os.path.join(os.path.dirname(__file__), '..', 'web')
hashes = []
for f in sorted(glob.glob(os.path.join(WEB, '*.html'))):
    for attrs, body in re.findall(r'<script([^>]*)>(.*?)</script>', open(f, encoding='utf-8').read(), re.S):
        if 'src=' in attrs or 'ld+json' in attrs or not body.strip():
            continue
        h = "'sha256-" + base64.b64encode(hashlib.sha256(body.encode('utf-8')).digest()).decode() + "'"
        if h not in hashes:
            hashes.append(h)
csp = '; '.join([
    "default-src 'self'",
    "script-src 'self' " + ' '.join(hashes),
    "style-src 'self' 'unsafe-inline'",
    "img-src 'self' data: blob:",
    "font-src 'self'",
    "media-src 'self' blob:",
    "connect-src 'self' https://script.google.com https://script.googleusercontent.com https://formsubmit.co",
    "frame-src 'none'",
    "object-src 'none'",
    "base-uri 'self'",
    "form-action 'self'",
    "frame-ancestors 'none'",
    "upgrade-insecure-requests",
])
out = f"""# Generado por tools/csp.py — no editar a mano
/*
  Content-Security-Policy: {csp}
  Strict-Transport-Security: max-age=63072000; includeSubDomains; preload
  X-Content-Type-Options: nosniff
  X-Frame-Options: DENY
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=(), usb=(), interest-cohort=()
  Cross-Origin-Opener-Policy: same-origin
  Cross-Origin-Resource-Policy: same-origin
  X-Permitted-Cross-Domain-Policies: none

/fonts/*
  Cache-Control: public, max-age=31536000, immutable
  Access-Control-Allow-Origin: *
  Cross-Origin-Resource-Policy: cross-origin

/js/*
  Cache-Control: public, max-age=31536000, immutable

/img/mail-hero.jpg
  Cross-Origin-Resource-Policy: cross-origin
"""
open(os.path.join(WEB, '_headers'), 'w', encoding='utf-8').write(out)
print(len(hashes), 'scripts en línea con hash')
