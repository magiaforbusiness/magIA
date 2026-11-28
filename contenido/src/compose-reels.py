#!/usr/bin/env python3
"""Compone reels/base.js y las páginas reels/<nombre>.html a partir de kit.html (logotipo literal de la web, partículas, destellos)."""
import re, os
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.abspath(os.path.join(here, '..', '..'))
kit = open(os.path.join(here, 'kit.html'), encoding='utf8').read()
web = open(os.path.join(root, 'web', 'index.html'), encoding='utf8').read()
def cut(txt, a, b): i = txt.index(a); return txt[i:txt.index(b, i)]
proj = cut(web, 'const projects=[', 'const art=')
art = [l for l in web.split('\n') if l.startswith('const art=') or l.startswith('const host=') or l.startswith('const crmArt=')]
logo = re.search(r'<svg class="mark".*?</svg>', web, re.S).group(0)
helpers = cut(kit, 'const FPS=30', 'const S=window.SCRIPT')
pre = "const S=window.REEL, TOTAL=S.total, CUTS=S.cuts, SEG=S.seg, B0=S.b0, BEND=S.cta;\nconst T=f=>f/FPS;\nconst easeOutBack=x=>{x=clamp(x);const c1=1.9,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};\n"
logojs = cut(kit, '/* ---------- Logotipos', 'const nodes=[];')
net = cut(kit, 'const nodes=[];', 'const grainC=grain;')
core = cut(kit, "const grainC=grain;", 'const NS=') if 'const NS=' in kit else ''
slam = cut(kit, 'function slam(', 'let ready=false;')
core = core[:core.index('__ICONS__')] if '__ICONS__' in core else core
base = '\n'.join([helpers, pre, logojs, net, core, slam])
common = open(os.path.join(here, 'reels', 'common.js'), encoding='utf8').read()
open(os.path.join(here, 'reels', 'base.js'), 'w', encoding='utf8').write(base + '\n' + common)
css = cut(kit, '<style>', '</style>')[7:]
extra = open(os.path.join(here, 'reels', 'extra.css'), encoding='utf8').read()
for tpl in sorted(f for f in os.listdir(os.path.join(here, 'reels')) if f.endswith('.tpl')):
    n = tpl[:-4]; t = open(os.path.join(here, 'reels', tpl), encoding='utf8').read()
    page = open(os.path.join(here, 'reels', 'page.html'), encoding='utf8').read()
    t = t.replace('__ART__', proj + '\n'.join(art))
    page = page.replace('__NAME__', n).replace('__CSS__', css + extra).replace('__LOGO__', logo).replace('__SCENES__', t.split('//@@JS@@')[0]).replace('__JS__', t.split('//@@JS@@')[1])
    open(os.path.join(here, 'reels', n + '.html'), 'w', encoding='utf8').write(page); assert logo in page
    print(n + '.html')
