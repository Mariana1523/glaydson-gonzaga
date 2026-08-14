# Glaydson Gonzaga · Catálogo de Experiências

Site organizado em arquivos separados por responsabilidade, montado em **três páginas**:

- `index.html` — página inicial (capa, quem somos, cardápio, contato)
- `massagens-terapeuticas.html` — Relaxante, Reflexologia, Facial, Drenagem Linfática
- `massagens-esportivas.html` — Liberação Miofascial, Pedras Quentes, Ventosaterapia

## Estrutura de pastas

```
index.html                    → página inicial (gerada automaticamente)
massagens-terapeuticas.html   → página das massagens terapêuticas (gerada automaticamente)
massagens-esportivas.html     → página das massagens esportivas (gerada automaticamente)
build.py                      → script que remonta as 3 páginas a partir de src/
css/
  style.css                   → todo o CSS do site
js/
  main.js                     → script de rolagem, revelação de seções e menu lateral
assets/
  images/                     → logo (verde e branca), favicon, foto do Glaydson e fotos de cada serviço
  videos/                     → vídeos usados nas seções de serviço
src/
  layout/
    head.html                 → tags <meta>, título (placeholder __TITLE__), favicon e fontes
    nav-home.html              → menu lateral fixo da página inicial
    nav-terapeuticas.html      → menu lateral fixo da página de massagens terapêuticas
    nav-esportivas.html        → menu lateral fixo da página de massagens esportivas
    shared-defs.html          → gradiente de SVG, barra de progresso e botão flutuante do WhatsApp
  components/
    01-cover.html                     → capa (com a logo)
    02-about.html                     → seção "Quem somos" (foto ao lado do texto)
    03-menu.html                      → cardápio com as 2 categorias (Terapêuticas / Esportivas)
    page-hero-terapeuticas.html       → topo da página de massagens terapêuticas
    04-service-relaxante.html
    05-service-reflexologia.html
    06-service-facial.html
    07-service-drenagem.html
    page-hero-esportivas.html         → topo da página de massagens esportivas
    08-service-miofascial.html
    09-service-pedras-quentes.html
    10-service-ventosaterapia.html
    contact.html                      → seção de contato/WhatsApp/Instagram + logo (usada nas 3 páginas)
```

## Como editar

1. Edite o arquivo relevante dentro de `src/` (um componente, o CSS ou o JS).
2. Rode `python3 build.py` na raiz do projeto para gerar as 3 páginas novamente.
3. Abra o `index.html` (ou as outras páginas) gerado no navegador para conferir.

Não é necessário nenhum servidor ou instalação — o `build.py` usa apenas Python padrão (nenhuma dependência externa).

Para adicionar/remover uma massagem de uma categoria, edite `src/components/03-menu.html` (lista de itens do card)
e a lista `PAGES` em `build.py` (qual componente de serviço entra em qual página).

## Publicando o site

Basta enviar a pasta inteira (com as 3 páginas `.html`, `css/`, `js/` e `assets/`) para qualquer hospedagem de
site estático. As pastas `src/` e o `build.py` são apenas para facilitar futuras edições e não são necessárias
para o site funcionar.

## Logo

A logo (versão verde e versão branca, para fundos escuros) fica em `assets/images/`. A versão branca usada na
capa e no rodapé é `assets/images/logo-white.png`.

## Botão do WhatsApp

O número e a mensagem padrão do botão flutuante ficam em `src/layout/shared-defs.html`, no atributo `href` do
link `wa-float`. O número que aparece na seção de contato de cada página fica em `src/components/contact.html`.

## Vídeos dos serviços

As seções de Reflexologia, Facial, Drenagem, Miofascial e Pedras Quentes usam vídeos em `assets/videos/`.
Para trocar por vídeos reais do Glaydson, basta substituir o arquivo `.mp4` correspondente (mesmo nome) ou
atualizar o atributo `src` do `<video>` no componente do serviço em `src/components/`.
