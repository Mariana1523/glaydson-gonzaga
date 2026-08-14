#!/usr/bin/env python3
"""
Build script for Glaydson Gonzaga - Catalogo de Experiencias

Assembles the modular source files (src/layout, src/components) plus the
external css/js/assets into three deployable pages at the project root:

  index.html                     -> home (capa, sobre, cardápio, contato)
  massagens-terapeuticas.html    -> relaxante, reflexologia, facial, pedras quentes, ventosaterapia
  massagens-esportivas.html      -> miofascial, drenagem

Run this after editing any file under src/ to regenerate the pages.

Usage:
    python3 build.py
"""
import os

ROOT = os.path.dirname(os.path.abspath(__file__))

def read(relpath):
    with open(os.path.join(ROOT, relpath), 'r', encoding='utf-8') as f:
        return f.read()

LAYOUT = 'src/layout'
COMPONENTS = 'src/components'

def assemble(title, nav_file, component_order):
    head = read(f'{LAYOUT}/head.html').replace('__TITLE__', title)
    shared_defs = read(f'{LAYOUT}/shared-defs.html')
    nav = read(f'{LAYOUT}/{nav_file}')
    main_js = read('js/main.js')

    body_sections = '\n'.join(read(f'{COMPONENTS}/{name}') for name in component_order)

    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
{head}
</head>
<body>
{shared_defs}
{nav}
{body_sections}
<script>
{main_js}
</script>
</body>
</html>
"""

PAGES = [
    (
        'index.html',
        'Glaydson Gonzaga · Massoterapeuta',
        'nav-home.html',
        ['01-cover.html', '02-about.html', '03-menu.html', 'contact.html'],
    ),
    (
        'massagens-terapeuticas.html',
        'Massagens Terapêuticas · Glaydson Gonzaga',
        'nav-terapeuticas.html',
        [
            'page-hero-terapeuticas.html',
            '04-service-relaxante.html',
            '05-service-reflexologia.html',
            '06-service-facial.html',
            '09-service-pedras-quentes.html',
            '10-service-ventosaterapia.html',
            'contact.html',
        ],
    ),
    (
        'massagens-esportivas.html',
        'Massagens Esportivas · Glaydson Gonzaga',
        'nav-esportivas.html',
        [
            'page-hero-esportivas.html',
            '08-service-miofascial.html',
            '07-service-drenagem.html',
            'contact.html',
        ],
    ),
]

def build():
    for filename, title, nav_file, component_order in PAGES:
        html = assemble(title, nav_file, component_order)
        out_path = os.path.join(ROOT, filename)
        with open(out_path, 'w', encoding='utf-8') as f:
            f.write(html)
        print(f'Built {out_path} ({len(html):,} bytes)')

if __name__ == '__main__':
    build()
