# Conceito e registro de decisões

## Fase 2 · Direções conceituais

Ponto de partida: as quatro direções do briefing. A direção B foi reformulada (justificativa abaixo). Cada direção teve duas variações, desenhadas em `exploracao/gerar.py` e montadas em `exploracao/exploracao.html`.

### A · Monograma G

- **Conceito.** O coração se abre no alto do lóbulo direito e a barra entra pela lateral, exatamente como no G do Montserrat usado no nome. Símbolo e nome passam a compartilhar a mesma letra.
- **Leitura do coração.** Pela silhueta completa: dois lóbulos e ponta em V. A abertura e a barra são lidas em segundo tempo.
- **Ligação.** Com o nome: G de Gorjão, desenhado com a lógica do G da própria fonte da assinatura. Com a cardiologia: o coração em si.
- **Risco.** O método letra + coração é o mesmo da referência 05; a barra vira ruído em 16 px; o D de Daniela fica de fora. A tentativa de incluir o D (haste do D no eixo central, rodadas 1 e 2) foi lida como coração partido e descartada.

### B · Dupla circulação (substitui "Traço contínuo")

- **Por que mudou.** "Traço contínuo" sozinho é um recurso, não um conceito. A circulação dupla dá motivo ao traço: o sangue percorre dois circuitos (pulmonar, curto; sistêmico, longo) que se encontram no coração.
- **Conceito.** Um traço só desenha o coração e, no entalhe, os dois circuitos se cruzam (B1) ou dão uma volta (B2). O cuidado contínuo vira desenho literal de circulação, sem ilustrar anatomia.
- **Leitura do coração.** Pela silhueta externa, que permanece inteira.
- **Ligação.** Com a cardiologia: fisiologia da circulação. Com a Dra.: continuidade do acompanhamento.
- **Risco.** Qualquer detalhe que desce do entalhe vira rachadura (B1) ou gota de sangue (B2, clichê de hemocentro).

### C · Arco aórtico

- **Conceito.** O lóbulo direito é maior e mais alto; ele não fecha no entalhe, passa por cima e pousa no lóbulo menor, como a aorta que sobe, faz o arco e desce. A assimetria tem motivo: o ventrículo esquerdo, o mais forte, aparece à direita numa vista frontal.
- **Leitura do coração.** Imediata: silhueta completa com ponta definida; a sobreposição está no alto, longe da ponta.
- **Ligação.** Com a cardiologia: anatomia abstraída (arco da aorta, ventrículo dominante). Com a Dra.: um gesto único e firme, que acolhe o lado menor.
- **Risco.** A proporção lóbulo menor à esquerda e maior à direita aparece também na referência 03. Precisa ser afastada no refinamento.

### D · Abraço

- **Conceito.** Dois pesos de traço: o pleno (a médica) envolve o fino (a paciente). A troca de espessura acontece na ponta, como numa pena, e cria profundidade sem sombra.
- **Leitura do coração.** Pela silhueta; o contraste reforça a sobreposição.
- **Ligação.** Com a Dra.: cuidado e acolhimento, a relação médica e paciente. Com a cardiologia: o arco aórtico da direção C serve de esqueleto.
- **Risco.** O traço fino desaparece abaixo de 32 px (exige versão reduzida). Modulação mal resolvida vira sombra projetada (D2). O contraste se afasta do Montserrat monolinha.

### Clichês evitados

Linha de eletrocardiograma, estetoscópio, cruz, coração vermelho preenchido, coração simétrico de emoji, gradientes, 3D, sombras, brilho, textura. Durante a exploração apareceram dois clichês não listados no briefing e que agora são regra: **coração partido** (qualquer traço no eixo central abaixo do entalhe) e **gota de sangue** (laço fechado dentro do coração).

### Esboços (numeração da prancha)

| Nº | Esboço | Direção | Situação |
|---|---|---|---|
| 01 | A1 Monograma G | A | finalista |
| 02 | A2 Monograma G assimétrico | A | descartado: soma de ideias, quina no entalhe |
| 03 | B1 Nó no entalhe | B | descartado: leitura de rachadura |
| 04 | B2 Laço da circulação | B | descartado: gota de sangue |
| 05 | C1 Arco aórtico com encaixe | C | base para o refinamento do C2 |
| 06 | C2 Arco aórtico contido | C | **finalista recomendado** |
| 07 | D1 Abraço | D | finalista |
| 08 | D2 Abraço caligráfico | D | descartado: modulação com cara de sombra |

### Finalistas

1. **C2 · Arco aórtico contido (recomendado).** Leitura imediata, conceito anatômico, sobrevive em 16 px sem versão simplificada, coerente com o Montserrat monolinha.
2. **D1 · Abraço.** O mais editorial e o mais fácil de contar; exige versão reduzida monolinha.
3. **A1 · Monograma G.** O mais tipográfico; perde em originalidade de método e deixa o D de fora.

### Registro das rodadas de exploração

| Rodada | O que mudou | Por quê |
|---|---|---|
| 1 | Primeiros 8 esboços, traço 7 | Abrir as direções |
| 2 | Traço 7 → 4,6; traços contínuos com junção em esquadria na ponta | O traço tinha o dobro da haste do Montserrat 400; junção da ponta com defeito; linhas no eixo central lidas como coração partido |
| 3 | Pena chata → traço de espessura variável construído geometricamente; cruzamentos maiores | A pena varrida serrilhava e parecia sombra; cruzamentos sumiam em 24 px |
| 4 | Sinalizador de arco grande calculado automaticamente; direção do arco corrigida; respiro recompõe o traço de cima | Quina nos lóbulos assimétricos; arco do C parava antes do encaixe; o corte do respiro furava o próprio traço de cima |

## Classificação das decisões até aqui

| Decisão | Classe | Origem |
|---|---|---|
| Paleta verde, taupe, marfim | Confirmada | logo atual e briefing |
| Nome em caixa alta, sem serifa geométrica | Confirmada | logo atual |
| Fonte Montserrat 400, tracking -15/1000 no nome | Inferida | sobreposição com o logo atual (bate em D, A, N, I, E, L, G, O, R) |
| Ponta inferior sempre definida | Inferida | referências 04, 05, 06, 07 |
| Um cruzamento principal com respiro | Inferida | referências 04 e 07 |
| Espessura base 4,6 em 100 | Complementar | proporção entre símbolo e haste do Montserrat na escala da assinatura |
| Proibir traço no eixo central e laço interno | Complementar | resultado da exploração (coração partido, gota) |
| Direção B reformulada como dupla circulação | Complementar | dar conceito ao traço contínuo |
| Assimetria com lóbulo maior à direita | Complementar | ventrículo esquerdo em vista frontal |

## Fase 3 · Refinamento

Aguardando a escolha do finalista.
