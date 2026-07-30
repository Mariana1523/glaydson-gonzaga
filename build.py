#!/usr/bin/env python3
"""
Build script for Glaydson Gonzaga - Catalogo de Experiencias

Assembles the modular source files (src/layout, src/components) plus the
external css/js/assets into a single deployable index.html at the project
root. Run this after editing any file under src/ to regenerate index.html.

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

# Order in which page sections are assembled
component_order = [
    '01-cover.html',
    '02-about.html',
    '03-menu.html',
    '04-service-relaxante.html',
    '05-service-reflexologia.html',
    '06-service-facial.html',
    '07-service-drenagem.html',
    '08-service-miofascial.html',
    '09-service-pedras-quentes.html',
    '10-service-ventosaterapia.html',
    '11-contact.html',
]

def build():
    head = read(f'{LAYOUT}/head.html')
    shared_defs = read(f'{LAYOUT}/shared-defs.html')
    nav = read(f'{LAYOUT}/nav.html')
    main_js = read('js/main.js')

    body_sections = '\n'.join(read(f'{COMPONENTS}/{name}') for name in component_order)

    html = f"""<!DOCTYPE html>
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

    out_path = os.path.join(ROOT, 'index.html')
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f'Built {out_path} ({len(html):,} bytes)')

if __name__ == '__main__':
    build()
