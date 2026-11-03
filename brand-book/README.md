# Brand Book Cah Cruz — v1.0

**Status:** documento canônico, novembro de 2026. O PDF tem 40 páginas em A4 horizontal, com fontes incorporadas e 81 links internos (sumário e referências cruzadas).

## Entregáveis

| Arquivo | O que é |
|---|---|
| `output/CAH_CRUZ_BRAND_BOOK_V1.0.pdf` | **Brand Book oficial.** Versão digital, RGB, ~4,5 MB. |
| `CAH_CRUZ_BRAND_BOOK.html` | Documento montado (gerado pelo build; não editar à mão). |
| `pages/` | **Arquivo-fonte editável**, um fragmento por seção. |
| `assets/tokens.css` | Biblioteca de especificações: cores, fontes, grid, espaçamento. |
| `assets/book.css`, `assets/book-base.css` | Componentes editoriais. |
| `ETAPA_1_DEFINICAO_DO_SISTEMA.md` | Especificações em texto, com o histórico de decisões. |
| `paleta-azuis.html`, `output/CAH_CRUZ_ESCOLHA_DO_AZUL.pdf` | Registro da escolha do azul (opção D). |
| `output/CAH_CRUZ_BRAND_BOOK_V0.5_PROTOTIPO*` | Protótipo anterior, mantido como histórico. |

## Estrutura (40 pp.)

0. Capa e "Como usar"
1. **Parte I · Fundação:** manifesto (3 pp.), território Domínio Vivido, personalidade, síntese e identidade verbal.
2. **Parte II · Sistema visual:** paleta, combinações com matriz de contraste, tipografia, escala, prancha, grid, modelos de composição, grafismos do MDI, biblioteca de elementos e assinatura nominativa.
3. **Parte III · Direção de arte:** fotografia (aprovada), enquadramentos e tratamento, materialidade.
4. **Parte IV · Em uso:** SCALA, Cah Cruz OS, instrumentos do MDI, hierarquia editorial, comunicação digital, documentos, papelaria.
5. **Parte V · Arquitetura e governança:** arquitetura de marca, endosso e nomenclatura, governança, ativos, versões e pendências.

Contracapa ao final.

## Como editar e gerar

```bash
python3 scripts/build.py                     # monta CAH_CRUZ_BRAND_BOOK.html, numera páginas e sumário
node scripts/render.js CAH_CRUZ_BRAND_BOOK.html output/CAH_CRUZ_BRAND_BOOK_V1.0   # PDF
# opções: --png (prévias por página) · --grid (prévias com o grid sobreposto)
```

- Cada página nova entra em `pages/` com o cabeçalho `<!--PAGE id=... theme=light|dark|wine part="..." sec="..." foot="..."-->`.
- Referências cruzadas: `{{p:id}}` vira o número da página, com link.
- Os estudos de composição da página de fotografia são pré-renderizados em JPEG (`assets/frames/`) para manter o PDF leve. Depois de editar o SVG deles, rode `node scripts/bake-frames.js CAH_CRUZ_BRAND_BOOK.html`.
- Requer Python 3, Playwright e Chromium.

## O que não foi produzido

- **Versão para gráfica** (PDF/X-4, CMYK FOGRA39, sangria e marcas de corte). Depende da prova de cor.
- **Arquivo em InDesign ou Affinity.** O arquivo-fonte editável atual é o conjunto HTML/CSS em `pages/`.

As demais pendências estão listadas na p. 39 do PDF.
