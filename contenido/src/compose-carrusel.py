#!/usr/bin/env python3
"""Compone carrusel.html (diapositivas 1080×1350) reutilizando logotipo, partículas, iconos y proyectos de kit.html / web/index.html."""
import re, os, json
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.abspath(os.path.join(here, '..', '..'))
kit = open(os.path.join(here, 'kit.html'), encoding='utf8').read()
web = open(os.path.join(root, 'web', 'index.html'), encoding='utf8').read()
def cut(txt, a, b): i = txt.index(a); return txt[i:txt.index(b, i)]
logo = re.search(r'<svg class="mark".*?</svg>', web, re.S).group(0)
helpers = cut(kit, 'const FPS=30', 'const S=window.SCRIPT')
logojs = cut(kit, '/* ---------- Logotipos', 'const nodes=[];')
net = cut(kit, 'const nodes=[];', 'const grainC=grain;')
icons = cut(kit, 'const NS=', 'const SERV=')
crm = cut(kit, '// CRM: hub y satélites', 'function setIcon')
iconfn = cut(kit, 'function setIcon', 'const fitW=')
art = cut(kit, 'const projects=[', '/* ---------- Cierre')
art = art[:art.rindex('const cardsScene')] if 'const cardsScene' in art else art
t = open(os.path.join(here, 'carrusel.tpl'), encoding='utf8').read()
data = json.dumps(json.load(open(os.path.join(here, 'carruseles.json'), encoding='utf8')), ensure_ascii=False)
for k, v in [('__LOGOJS__', logojs), ('__LOGO__', logo), ('__HELPERS__', helpers), ('__NET__', net), ('__ICONS__', icons), ('__CRM__', crm), ('__ICONFN__', iconfn), ('__ART__', art), ('__DATA__', data)]:
    t = t.replace(k, v)
open(os.path.join(here, 'carrusel.html'), 'w', encoding='utf8').write(t); assert logo in t; print('carrusel.html', len(t))
