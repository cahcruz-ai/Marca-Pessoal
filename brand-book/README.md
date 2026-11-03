# Brand Book Cah Cruz

Status: **Etapa 2 — protótipo de direção de arte, aguardando validação.**

| Arquivo | Conteúdo |
|---|---|
| `ETAPA_1_DEFINICAO_DO_SISTEMA.md` | Paleta, tipografia, grid, princípios e checklist de validação |
| `prototipo-etapa2.html` | Fonte editável das páginas: Capa · Manifesto (3 pp., texto de Cah) · Paleta · Direção fotográfica |
| `paleta-azuis.html` | Prancha de escolha do azul (escolhido: D · #0F1F3B) |
| `assets/ref/` | Referência de clima aprovada (enviada por Cah; não é fotografia de Cah; uso interno) |
| `assets/tokens.css` | Tokens do sistema: cores, fontes, grid, espaçamento |
| `assets/fonts/` | Newsreader, IBM Plex Sans/Mono, Caveat (SIL OFL 1.1) |
| `output/CAH_CRUZ_BRAND_BOOK_V0.5_PROTOTIPO.pdf` | PDF vetorial, A4 horizontal, fontes incorporadas |
| `output/*_p1.png`, `*_p2.png` | Prévias em alta resolução |
| `output/*_grid.png` | Prévias com o grid de 12 colunas sobreposto |

Os estudos de composição da página de fotografia são pré-renderizados em JPEG para manter o PDF leve. Depois de editar o SVG deles, rode `node scripts/bake-frames.js prototipo-etapa2.html`.

Para gerar novamente: `node scripts/render.js prototipo-etapa2.html output/CAH_CRUZ_BRAND_BOOK_V0.5_PROTOTIPO --grid`
(requer Playwright e Chromium). Abra o HTML com `?grid` para ver as colunas.
