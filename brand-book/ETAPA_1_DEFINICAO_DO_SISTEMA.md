# Cah Cruz — Brand Book · Especificações do sistema

> **v1.0 (nov 2026):** Brand Book completo publicado em `output/CAH_CRUZ_BRAND_BOOK_V1.0.pdf` (40 pp.). Este arquivo reúne as especificações em texto e o histórico das decisões. Em caso de divergência, prevalece o PDF v1.0.

> **v0.3:** Cah escolheu o azul **D · `#0F1F3B`** (Azul Governo, o mesmo do Cah Cruz OS) entre quatro opções. O `#183F7C` da v0.2 foi descartado por ser claro demais.

> **v0.4:** dourado aprovado como cor de detalhe. **Direção fotográfica aprovada pela Cah**, tendo como referência de clima a imagem enviada por ela (`assets/ref/referencia-clima-01.webp`).

> **v0.5:** **Manifesto** de autoria da Cah diagramado em 3 páginas (abertura em azul, corpo em creme, assinatura em vinho), com o texto integral, sem edição. A tese da capa foi alinhada ao fechamento do manifesto: "A experiência fundamenta. O conhecimento esclarece. O método estrutura. E a ação materializa."

**Versão 0.5 · Protótipo de direção · Novembro 2026 · Status: EM VALIDAÇÃO**

> **v0.2:** a paleta foi substituída pela direção **Governo Vivo**, com o azul do ebook de referência, a pedido da Cah. A paleta v0.1 (petróleo/bordô) foi descartada.

> Tudo neste documento é **proposta de direção**. Nada aqui está aprovado até a validação explícita da Cah Cruz.

---

## 0. Base de análise: o que foi e o que não foi analisado

| Insumo | Situação |
|---|---|
| Briefing estratégico (prompt mestre) | Analisado integralmente |
| Referências visuais | **v0.2:** recebidos (1) o estudo "Direções cromáticas" com 24 pins, (2) a foto de um ebook de capa azul, (3) um vídeo de um planner azul-profundo com páginas vinho e listras rosa, (4) uma tela do Cah Cruz OS. Usados como **inspiração** para a paleta; nenhum layout foi copiado. |
| Logotipo, cores ou fontes já aprovados | **Não existem no repositório.** Tudo é proposta nova. |
| Fotografias reais de Cah | **Não há nenhuma.** As páginas usam espaços reservados e estudos de composição desenhados, sinalizados como tal. |
| Dados biográficos | Não fornecidos. Nenhum fato biográfico foi inventado. |

**Pendência:** se você enviar referências (links ou imagens), eu faço uma leitura separando *inspiração* de *decisão* e reviso esta etapa.

---

## 1. Princípio de direção

**Tensão central:** a precisão do método × a humanidade de quem o construiu.

Três linguagens formam **um único sistema**, cada uma com uma função fixa:

| Camada | Representa | Recursos | Proporção de uso |
|---|---|---|---|
| 01 Editorial | pensamento, autoria | serifada em grande escala, respiro, ritmo de leitura | dominante nas aberturas |
| 02 Técnica | método, estrutura | grid aparente, numeração, fios, indicadores em mono, diagramas | presente em toda página, de forma discreta |
| 03 Intervenção humana | autora em ação | sublinhados, círculos, notas manuscritas em rosa queimado | **no máximo 1 ou 2 por página** |

**Regra de ouro da intervenção:** a anotação manual precisa ter função (revisar, apontar, validar). Ela nunca é ornamento. Na capa do protótipo, por exemplo, a única nota manuscrita é literalmente uma marca de revisão ("hipótese editorial — validar").

**Assinatura reconhecível sem logotipo:**
- Grid de 12 colunas visível como fios finos.
- Régua técnica com marcações no topo.
- Indicadores em mono, em caixa alta.
- Contraste entre a serifada leve em escala monumental e a mono minúscula.
- Uma única intervenção em rosa por página.

---

## 2. Paleta cromática v0.2: "Governo Vivo" com o azul do ebook (proposta em validação)

**Pedido da Cah:** usar a direção Governo Vivo, mas trocando o azul pelo azul da capa do ebook.

**Decisão (v0.3):** a v0.2 usava `#183F7C`, claro demais. Na prancha de escolha (`paleta-azuis.html`), a Cah escolheu **D · `#0F1F3B`**, o azul que a barra lateral do Cah Cruz OS já usa. Assim, marca e plataforma compartilham o mesmo azul.

| Nome | HEX | RGB | CMYK referencial* | Função | Área |
|---|---|---|---|---|---|
| **Vinho** | `#651B32` | 101 · 27 · 50 | ≈ 30 · 95 · 60 · 40 | assinatura, ênfase, ação principal | 8% |
| **Azul Governo** ✔ | `#0F1F3B` | 15 · 31 · 59 | ≈ 100 · 85 · 40 · 50 | sistema, estrutura, institucional | 25% |
| **Creme** | `#F5F0E8` | 245 · 240 · 232 | ≈ 3 · 4 · 8 · 0 | campo, leitura, papel | 50% |
| **Rosa antigo** | `#C98F9A` | 201 · 143 · 154 | ≈ 15 · 50 · 25 · 0 | humanidade, intervenção (sobre azul ou fundos escuros) | 5% |
| **Tinta** | `#171216` | 23 · 18 · 22 | ≈ 70 · 70 · 60 · 85 | legibilidade, texto | 12% |

**Tons derivados (funcionais):**
- Rosa profundo `#A35F6C`: anotação manuscrita sobre o creme.
- Creme sombra `#E4DCCF`: fios e divisórias.

\* O CMYK é estimado. A conversão oficial deve usar o perfil ICC **ISO Coated v2 (FOGRA39)** e passar por prova física.

### Contraste WCAG 2.1 (calculado)

| Combinação | Razão | Uso |
|---|---|---|
| Tinta sobre Creme | **16,32 : 1** | texto corrido (AAA) |
| Tinta sobre Azul | 1,13 : 1 | **proibido**: azul e tinta não se sobrepõem |
| Creme sobre Vinho | **10,54 : 1** | chamadas, botão de ação principal (AAA) |
| Creme sobre Azul | **14,47 : 1** | campos institucionais, capas (AAA) |
| Rosa antigo sobre Azul | 6,16 : 1 | notas manuscritas, destaques (AA) |
| Dourado sobre Azul | 5,11 : 1 | fios, selos, números de marco (nunca texto corrido) |
| Rosa profundo sobre Creme | 4,20 : 1 | anotações sobre papel (AA para texto grande) |
| Rosa antigo sobre Creme | 2,35 : 1 | **proibido para texto**; só superfícies e fios |
| Vinho sobre Azul | 1,37 : 1 | **proibido para texto**; só justaposição de campos |

**Regra para o Cah Cruz OS:** a cor nunca é o único sinal de um status. Pendente, em análise e concluído também levam rótulo de texto.

**Dourado Detalhe (aprovado na v0.4):** `#B0894F` (RGB 176 · 137 · 79). Foi amostrado da referência de clima (clipe e anel) e ajustado para leitura sobre o azul (5,11 : 1).
- **Onde usar:** fios finos (≤ 0,5 pt), selos e marcos de jornada (como os selos do Cah Cruz OS), numeração de marco, pequenos ícones.
- **No impresso:** hot stamping fosco ou relevo, com referência metálica tipo Pantone 872 C (validar com o fornecedor).
- **Limite:** ≤ 2% da área.
- **Proibido:** texto corrido, grandes áreas, degradês "luxo", dourado sobre creme para informação (2,83 : 1).
- **Na fotografia:** dourado só em objetos reais de uso (clipe, anel, caneta), nunca como cenário de ostentação.

## 3. Sistema tipográfico (famílias reais e licenciadas)

| Função | Família | Licença | Pesos oficiais | Por que esta família |
|---|---|---|---|---|
| **A · Editorial serifada** | **Newsreader** (Production Type) | SIL OFL 1.1, gratuita para uso comercial | 300 Light (display) · 400 · 500 · *Itálico 350* | Tem eixo óptico de 6 a 72 pt: fica refinada nos títulos grandes e legível nos textos pequenos. Personalidade intelectual sem soar artificial. |
| **B · Técnica sans** | **IBM Plex Sans** | SIL OFL 1.1 | 300 · 400 · 500 · 600 · *Itálico 400* | Família ampla, de construção racional e precisa. Funciona bem em tela e no impresso. |
| **B′ · Indicadores** (variante técnica) | **IBM Plex Mono** | SIL OFL 1.1 | 400 · 500 | Numeração, coordenadas, rótulos e metadados. É o que dá a voz técnica do sistema. |
| **C · Intervenção manual** | **Caveat** *(provisória)* | SIL OFL 1.1 | 500 | Escrita legível e natural. **Recomendação:** substituir pela caligrafia real da Cah, digitalizada e vetorizada. Seria a única camada impossível de copiar. **Pendente.** |

Todas estão no Google Fonts e já foram incorporadas ao repositório em `assets/fonts/`.

### Escala tipográfica (impresso, A4 horizontal)

| Nível | Família / peso | Tamanho / entrelinha | Tracking | Uso |
|---|---|---|---|---|
| Display | Newsreader 300, opsz 72 | 160–220 pt / 1,0 | −25 | capas, nome |
| H1 | Newsreader 250–300 | 58 pt / 1,0 | −20 | número de seção |
| H2 | Newsreader 380 + itálico 340 | 27–30 pt / 1,0 | −12 | título de página |
| H3 | Newsreader 400 | 18 pt / 1,15 | −5 | subtítulo |
| H4 / Lead | Newsreader 400 | 10–11 pt / 1,3 | 0 | abertura de texto |
| H5 | Plex Sans 500, caixa alta | 6,4 pt | +160 | sobretítulos |
| H6 / Indicador | Plex Mono 400, caixa alta | 5,3–5,6 pt / 1,45 | +80 | rótulos, paginação, coordenadas |
| Corpo | Plex Sans 400 | 6,9–8 pt / 1,55 | 0 | texto corrido |
| Legenda | Plex Sans 400 | 5,8 pt / 1,42 | 0 | legendas |
| Nota manual | Caveat 500 | 13–15 pt | 0 | intervenção (máximo de 2 por página) |

**Alinhamento:** sempre à esquerda, sem justificar. **Proibido:** serifada em caixa alta espaçada; sans em títulos grandes; manuscrita em texto corrido; mais de três famílias por peça.

---

## 4. Grid e arquitetura editorial

- **Formato:** A4 horizontal, 297 × 210 mm.
- **Margens:** 14 mm nas laterais e no topo; 16 mm na base (onde fica o rodapé).
- **Grid:** 12 colunas de 18,75 mm, com *gutter* de 4 mm. A área útil tem 269 × 180 mm.
- **Início de cada coluna (x, em mm):** 14 · 36,75 · 59,5 · 82,25 · 105 · 127,75 · 150,5 · 173,25 · 196 · 218,75 · 241,5 · 264,25.
- **Módulo de espaçamento:** 2 mm. Escala: 2 · 4 · 8 · 12 · 16 · 24 · 32 mm.
- **Divisão recorrente:** 3 + 9 colunas (página técnica e de fotografia) e 8 + 4 colunas (capa e aberturas).
- **Marcadores fixos:** cabeçalho em mono a 12 mm do topo, fio a 18,6 mm, rodapé a 197,6 mm.

Os quatro modelos de composição (abertura, conceitual, técnica e aplicação) serão especificados na Etapa 3. Os dois protótipos já mostram os modelos **Abertura** (8 + 4) e **Técnica/fotográfica** (3 + 9). Em `output/*_grid.png` dá para ver as colunas sobrepostas a cada página.

---

## 5. Princípios editoriais

1. **Toda página tem uma função**: posicionar, explicar, especificar, exemplificar ou demonstrar.
2. **Hipótese não é decisão.** Itens não validados levam a marca "proposta" ou "em validação".
3. **Nada fictício apresentado como real.** Fotos, mockups, logotipos e depoimentos inexistentes aparecem sempre sinalizados.
4. **Densidade e respiro se alternam.** Uma página monumental, depois uma página técnica.
5. **Linguagem verbal:** direta, adulta e precisa. Sem clichês motivacionais e sem referências religiosas explícitas. Valores como honra, responsabilidade, prudência e excelência aparecem na forma, não em slogans.

---

## 6. Especificações técnicas de saída

- Renderização a partir de HTML/CSS com Chromium (`scripts/render.js`), gerando PDF vetorial em RGB.
- **Fontes incorporadas** (verificado com `pdffonts`). Observação: as fontes variáveis (Newsreader, Plex Sans, Caveat) entram no PDF como Type 3. Continuam vetoriais e incorporadas, mas o arquivo-fonte (master) para gráfica deve ser montado em InDesign ou Affinity com as fontes estáticas.
- Os "estudos de composição" são desenhos vetoriais em SVG, não imagens.
- **Versão para impressão (PDF/X-4 com sangria e perfil FOGRA39) não é gerada por esta ferramenta.** Ela fica pendente para a etapa de fechamento de arquivo.

---

## 7. Decisões a validar (checklist para a Cah)

- [ ] Direção geral da capa: azul e creme, nome monumental que atravessa os dois campos
- [x] Direção cromática: Governo Vivo com o azul do ebook (decidido pela Cah)
- [x] Azul: opção D `#0F1F3B` (escolhido pela Cah)
- [ ] Conferir o azul `#0F1F3B` em prova impressa
- [x] Dourado como cor de detalhe (fios, selos, hot stamping; ≤ 2%)
- [ ] Trio tipográfico Newsreader + IBM Plex + camada manual (§3)
- [ ] Substituir Caveat pela sua caligrafia real (recomendado)
- [ ] "Domínio Vivido" como nome de território (hoje marcado como hipótese)
- [ ] Frase de tese: "A experiência fundamenta. O método estrutura. A identidade materializa."
- [x] Direção fotográfica "a autoridade em ação" (aprovada, com a referência de clima enviada)
- [ ] Ensaio fotográfico real: data, local e fotógrafo (pré-requisito para a versão final)
- [ ] Envio de referências visuais, se houver
