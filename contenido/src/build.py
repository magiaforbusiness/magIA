#!/usr/bin/env python3
"""Lee guiones.json y genera, para cada vídeo, scripts/<nombre>.js (animación) y calcula los instantes de golpe (cuts)."""
import json, os
here = os.path.dirname(os.path.abspath(__file__))
G = json.load(open(os.path.join(here, 'guiones.json'), encoding='utf8'))

def derive(g):
    cuts = {}; booms = []
    def hit(f, i): cuts[f] = max(cuts.get(f, 0), i)
    seg = {0, g['total']}
    for s in g['scenes']:
        seg.add(s['f0']); seg.add(s['f1']); t = s['type']
        if t == 'hook':
            n = len(s['lines']); s['hits'] = [s['f0'] + 15 * k for k in range(n)]
            for k, f in enumerate(s['hits']): hit(f, .7 if k == 0 else (.9 if k == n - 1 else .4))
        elif t == 'icon':
            hit(s['f0'], 1.0); hit(s['f0'] + 30, .25); booms.append(s['f0'])
        elif t in ('list', 'steps'):
            if t == 'steps': hit(s['f0'], 1.0); booms.append(s['f0'])
            step = s.get('step', 30); first = s.get('first', s['f0'] + 30 if t == 'list' else s['f0'])
            s['first'] = first; s['step'] = step
            hit(s['f0'], .6)
            s['hits'] = [first + step * k for k in range(len(s['items']))]
            for f in s['hits']: hit(f, .5)
        elif t == 'cards':
            s['hits'] = [s['f0'] + s['step'] * k for k in range(len(s['items']))]
            for f in s['hits']: hit(f, .6)
            hit(s['f0'], 1.0); booms.append(s['f0'])
        elif t == 'cta':
            hit(s['f0'], 1.0); booms.append(s['f0'])
    for f in cuts: seg.add(f)
    g['cuts'] = [{'f': f, 'i': i} for f, i in sorted(cuts.items())]
    g['seg'] = sorted(seg); g['booms'] = sorted(booms)
    return g

os.makedirs(os.path.join(here, 'scripts'), exist_ok=True)
for name, g in G.items():
    g = derive(g); g['name'] = name
    open(os.path.join(here, 'scripts', name + '.js'), 'w', encoding='utf8').write('window.SCRIPT=' + json.dumps(g, ensure_ascii=False) + ';')
    json.dump(g, open(os.path.join(here, 'scripts', name + '.json'), 'w', encoding='utf8'), ensure_ascii=False)
    print(name, g['total'], 'cuts', len(g['cuts']), 'booms', g['booms'])
