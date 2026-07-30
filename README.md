# Glaydson Gonzaga · Catálogo de Experiências

Site de página única, organizado em arquivos separados por responsabilidade.

## Estrutura de pastas

```
index.html          → página final, pronta para publicar (gerada automaticamente)
build.py             → script que remonta o index.html a partir de src/
css/
  style.css          → todo o CSS do site
js/
  main.js            → script de rolagem, revelação de seções e menu lateral
assets/
  images/            → logo, favicon, foto do Glaydson e fotos de cada serviço
  videos/            → vídeos usados nas seções de serviço
src/
  layout/
    head.html        → tags <meta>, título, favicon e fontes
    nav.html         → menu lateral fixo (pontinhos de navegação)
    shared-defs.html → gradiente de SVG, barra de progresso e botão flutuante do WhatsApp
  components/
    01-cover.html               → capa
    02-about.html                → seção "Quem somos" (com a foto do Glaydson)
    03-menu.html                 → cardápio de experiências
    04-service-relaxante.html
    05-service-reflexologia.html
    06-service-facial.html
    07-service-drenagem.html
    08-service-miofascial.html
    09-service-pedras-quentes.html
    10-service-ventosaterapia.html
    11-contact.html              → seção de contato/WhatsApp/Instagram
```

## Como editar

1. Edite o arquivo relevante dentro de `src/` (um componente, o CSS ou o JS).
2. Rode `python3 build.py` na raiz do projeto para gerar um novo `index.html`.
3. Abra o `index.html` gerado no navegador para conferir.

Não é necessário nenhum servidor ou instalação — o `build.py` usa apenas Python padrão (nenhuma dependência externa).

## Publicando o site

Basta enviar a pasta inteira (com `index.html`, `css/`, `js/` e `assets/`) para qualquer hospedagem de site estático. As pastas `src/` e o `build.py` são apenas para facilitar futuras edições e não são necessárias para o site funcionar.

## Botão do WhatsApp

O número e a mensagem padrão do botão flutuante ficam em `src/layout/shared-defs.html`, no atributo `href` do link `wa-float`.
