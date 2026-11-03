#!/usr/bin/env python3
"""Monta o Brand Book Cah Cruz a partir dos fragmentos em pages/.

- Páginas-base (base-*.html) já trazem cabeçalho e rodapé próprios.
- Fragmentos novos contêm uma ou mais páginas, cada uma aberta por:
  <!--PAGE id=... theme=light|dark|wine part="..." sec="..." foot="..." frame=0|1-->
  O build injeta cabeçalho, régua, rodapé e numeração.
- Referências cruzadas: {{p:id}} vira o número da página com aquele id.
Uso: python3 scripts/build.py  ->  CAH_CRUZ_BRAND_BOOK.html
"""
import re, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
P = ROOT / 'pages'
VERSION = 'v1.0'

ORDER = [
    ('base', 'base-capa.html', 'capa'),
    ('frag', '01-abertura.html', None),
    ('frag', '02-parte1.html', None),
    ('base', 'base-mf1.html', 'manifesto'),
    ('base', 'base-mf2.html', 'manifesto-2'),
    ('base', 'base-mf3.html', 'manifesto-3'),
    ('frag', '03-territorio.html', None),
    ('frag', '04-parte2.html', None),
    ('base', 'base-paleta.html', 'paleta'),
    ('frag', '05-sistema.html', None),
    ('frag', '06-parte3.html', None),
    ('base', 'base-foto.html', 'fotografia'),
    ('frag', '07-arte.html', None),
    ('frag', '08-parte4.html', None),
    ('frag', '09-aplicacoes.html', None),
    ('frag', '10-parte5.html', None),
    ('frag', '11-governanca.html', None),
]

ATTR = re.compile(r'(\w+)=(?:"([^"]*)"|(\S+))')

def parse_frag(text):
    parts = re.split(r'<!--PAGE (.*?)-->', text, flags=re.S)
    pages = []
    for i in range(1, len(parts), 2):
        meta = {m.group(1): (m.group(2) if m.group(2) is not None else m.group(3)) for m in ATTR.finditer(parts[i])}
        pages.append((meta, parts[i + 1]))
    return pages

def wrap(meta, body, n):
    theme = meta.get('theme', 'light')
    cls = f"page bk {theme} {meta.get('cls','')}".strip()
    head = ''
    if meta.get('frame', '1') == '1':
        grain = '<div class="abs grain-full"></div>' if theme in ('dark', 'wine') else ''
        head = (f'{grain}<div class="abs mono bk-hl">{meta.get("part","")}</div>'
                f'<div class="abs mono bk-hr">{meta.get("sec","")} &nbsp;&nbsp;&nbsp; p. {n:02d}</div>'
                f'<div class="abs bk-rule"></div>')
        foot = (f'<div class="abs mono bk-ft"><span>Cah Cruz · Brand Book · {VERSION}</span>'
                f'<span>{meta.get("foot","")}</span></div>')
    else:
        foot = ''
    return f'<section class="{cls}" id="{meta.get("id","")}">\n{head}\n{body}\n{foot}\n</section>\n'

def main():
    out, ids, n = [], {}, 0
    for kind, fname, pid in ORDER:
        f = P / fname
        if not f.exists():
            continue
        txt = f.read_text()
        if kind == 'base':
            n += 1
            ids[pid] = n
            txt = txt.replace('{{PG}}', f'{n:02d}')
            txt = re.sub(r'<section class="page ([^"]+)">', lambda m: f'<section class="page {m.group(1)}" id="{pid}">', txt, count=1)
            out.append(txt)
        else:
            for meta, body in parse_frag(txt):
                n += 1
                if 'id' in meta:
                    ids[meta['id']] = n
                out.append(wrap(meta, body, n))
    html = '\n'.join(out)
    html = re.sub(r'\{\{p:([\w-]+)\}\}', lambda m: f'<a href="#{m.group(1)}" style="color:inherit;text-decoration:none">{ids.get(m.group(1), 0):02d}</a>', html)
    html = html.replace('{{TOTAL}}', str(n))
    defs = (P / '_defs.html').read_text()
    doc = f'''<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8">
<title>Cah Cruz — Brand Book {VERSION}</title>
<link rel="stylesheet" href="assets/tokens.css">
<link rel="stylesheet" href="assets/book-base.css">
<link rel="stylesheet" href="assets/book.css">
</head><body>
{defs}
{html}
<script>if(location.search.includes('bake'))document.documentElement.classList.add('baking');
if(location.search.includes('grid'))document.documentElement.classList.add('gridview');</script>
</body></html>'''
    (ROOT / 'CAH_CRUZ_BRAND_BOOK.html').write_text(doc)
    print(f'{n} páginas'); print({k: v for k, v in ids.items()})

if __name__ == '__main__':
    main()
