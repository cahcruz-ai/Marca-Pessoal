# Brand Book Cah Cruz — V0.6 · Edição de Direção

**Status:** edição de direção, novembro de 2026. Copy integral do manuscrito *CAH_CRUZ_BRAND_BOOK_COPY_COMPLETA_V0.6*, diagramada página por página: 40 páginas editoriais mais o anexo de produção.

**Aprovado:** apenas a direção D, azul `#0F1F3B`. Todo o resto está marcado na própria página como Proposto, Reservado ou Referencial. A V1.0 só deve ser emitida após revisão e aprovação da direção da marca (ver p. 40).

## Entregáveis

| Arquivo | O que é |
|---|---|
| `output/CAH_CRUZ_BRAND_BOOK_V0.6.pdf` | PDF digital, A4 horizontal, RGB, fontes incorporadas, sumário com links. |
| `pages/` | Arquivo-fonte editável, um arquivo por parte (`v-a` a `v-f`) mais capa e manifesto (`base-*`). |
| `assets/tokens.css` | Tokens: cores, fontes, grid. |
| `assets/v06.css`, `assets/book.css`, `assets/book-base.css` | Estilos e componentes. |
| `assets/fonts/` | EB Garamond e Lato (propostas) e Caveat (candidata manual em teste). Todas sob SIL OFL. |
| `ETAPA_1_DEFINICAO_DO_SISTEMA.md` | Histórico de decisões das versões anteriores. |
| `output/CAH_CRUZ_BRAND_BOOK_V0.5_PROTOTIPO*` | Referência editorial V0.5 citada no manuscrito. |

## Como gerar

```bash
python3 scripts/build.py                                               # monta e numera
node scripts/render.js CAH_CRUZ_BRAND_BOOK.html output/CAH_CRUZ_BRAND_BOOK_V0.6   # PDF
```

## Não produzido

- Versão para impressão: depende do perfil ICC e da prova da gráfica.
- Arquivo em InDesign ou Affinity.
- Fotografias reais de Cah.
