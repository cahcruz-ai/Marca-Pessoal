# Página da bio — Cah Cruz

Página única, leve (~450 KB no total), feita para o link da bio do Instagram.
HTML e CSS puros: sem JavaScript, sem dependências, abre rápido no navegador do Instagram.

## Como colocar os links

Abra `index.html` e cole cada endereço dentro de `href=""`.
Enquanto um `href` estiver vazio, o item aparece como **"em breve"** e não é clicável —
nenhum link quebrado vai ao ar. No rodapé, Instagram / LinkedIn / E-mail ficam ocultos até receberem link
(para e-mail use `href="mailto:seu@email.com"`).

## Publicar

Qualquer hospedagem de arquivos estáticos serve (Vercel, Netlify, GitHub Pages, Hostinger):
basta publicar a pasta `bio/` inteira.

## Fontes

Provisórias e livres (SIL OFL), na pasta `assets/fonts/`: Fraunces (no lugar de New Spirit),
Source Sans 3 e Caveat (no lugar de Gladly Mailed). Com as licenças de New Spirit e Gladly Mailed,
basta adicionar os `@font-face` em `assets/bio.css` — os nomes já estão no topo da fila de cada fonte.

## Foto

`assets/img/cah.jpg` — escolhida entre as fotos enviadas no Drive. Para trocar, substitua o arquivo
mantendo o nome (formato vertical).

## Versão em arquivo único

`cah-cruz-bio.html` é a mesma página com CSS, fontes e foto embutidos num só arquivo
(abre sozinho, sem a pasta `assets/`). Ao editar a página, edite `index.html` e gere esta versão de novo.
