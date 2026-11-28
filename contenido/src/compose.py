#!/usr/bin/env python3
"""Compone kit.html a partir de kit.tpl: logotipo literal de la web, partículas, iconos y proyectos reales de web/index.html."""
import re, os
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.abspath(os.path.join(here, '..', '..'))
web = open(os.path.join(root, 'web', 'index.html'), encoding='utf8').read()
r2 = open(os.path.join(root, 'video', 'reel2.html'), encoding='utf8').read()
def cut(txt, start, end):
    a = txt.index(start); b = txt.index(end, a); return txt[a:b]
logo = re.search(r'<svg class="mark".*?</svg>', web, re.S).group(0)
helpers = cut(r2, 'const FPS=30', '/* ---------- Línea de tiempo')
logojs = cut(r2, '/* ---------- Logotipos', 'const nodes=[];')
net = cut(r2, 'const nodes=[];', 'const grainC=grain;')
icons = cut(r2, 'const NS=', 'const SERV=')
crm = cut(r2, '// CRM: hub y satélites', 'function fitTitles')
iconfn = cut(r2, 'function setIcon', 'function drawDots')
proj = cut(web, 'const projects=[', 'const art=')
art = [l for l in web.split('\n') if l.startswith('const art=') or l.startswith('const host=') or l.startswith('const crmArt=')]
assert len(art) == 3 and 'projects' in proj
# CRM usa panels[2]: en el motor los paneles se llaman igual
t = open(os.path.join(here, 'kit.tpl'), encoding='utf8').read()
for k, v in [('__LOGOJS__', logojs), ('__LOGO__', logo), ('__HELPERS__', helpers), ('__NET__', net), ('__ICONS__', icons), ('__CRM__', crm), ('__ICONFN__', iconfn), ('__ART__', proj + '\n'.join(art))]:
    t = t.replace(k, v)
open(os.path.join(here, 'kit.html'), 'w', encoding='utf8').write(t); assert logo in t
print('kit.html', len(t))
