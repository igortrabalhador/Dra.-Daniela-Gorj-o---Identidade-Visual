"""Monta exploracao.html com os 8 esboços (preto sobre branco, mesmo tamanho, numerados)."""
import re, os, html
H = os.path.dirname(os.path.abspath(__file__))
def inner(k):
    s = open(os.path.join(H, f'esboco-{k}.svg')).read()
    return re.search(r'<path d="([^"]+)"', s).group(1)

E = [
 ('A1', 'A', 'Monograma G', 'O coração abre no alto do lóbulo direito e a barra entra como no G do Montserrat, a mesma fonte do nome.',
  'Lê coração primeiro e G em seguida, o que é a ordem certa. A barra conversa diretamente com o G de "GORJÃO". Fraqueza: o método letra + coração é o mesmo da referência 05, e a letra D de Daniela ficou de fora. Em 16 px a barra vira um ponto e a abertura some.'),
 ('A2', 'A', 'Monograma G assimétrico', 'Mesma ideia sobre a silhueta de lóbulos desiguais.',
  'Duas ideias fortes ao mesmo tempo (letra e assimetria) disputam atenção. O entalhe fica com uma quina aguda que não é intencional. Descartado: soma em vez de síntese.'),
 ('B1', 'B', 'Nó no entalhe', 'Um traço só. Cada lóbulo passa do entalhe e cruza o outro: as duas circulações se encontram no coração.',
  'Conceito bom, desenho fraco. As duas pontas que descem do entalhe repetem a leitura de rachadura que já tinha aparecido na rodada 1 (coração partido), que é inaceitável para uma cardiologista. Em tamanho pequeno vira ruído.'),
 ('B2', 'B', 'Laço da circulação', 'No entalhe o traço desce, dá uma volta e sobe para o outro lóbulo.',
  'Leitura imediata, mas a volta interna é lida como gota de sangue dentro do coração: o clichê de hemocentro e doação de sangue. Descartado por esse motivo, mesmo sendo o mais legível da direção B.'),
 ('C1', 'C', 'Arco aórtico com encaixe', 'O lóbulo maior se ergue como o arco da aorta, passa por cima do menor e pousa dentro dele. O menor segue por baixo.',
  'Silhueta com personalidade: o lóbulo direito mais alto dá movimento sem perder a ponta. O encaixe mostra quem passa por cima, mas a ponta que sobra do lóbulo menor é pequena e em 24 px vira um risco solto.'),
 ('C2', 'C', 'Arco aórtico contido', 'O arco passa sobre o entalhe e pousa no lóbulo menor, que termina escondido sob ele.',
  'O mais limpo da exploração: um único gesto, uma única sobreposição, leitura de coração instantânea até 16 px. A assimetria tem motivo anatômico: o ventrículo esquerdo, que bombeia para o corpo todo, é o mais forte, e numa vista de frente ele aparece à direita de quem olha, como no desenho. Risco: a proporção lóbulo menor à esquerda e maior à direita também aparece na referência 03; o refinamento precisa afastar a silhueta.'),
 ('D1', 'D', 'Abraço', 'O arco em traço pleno (a médica) envolve o lóbulo menor em traço fino (a paciente). A mudança de espessura acontece na ponta, como numa pena.',
  'O esboço com mais cara de estúdio: o contraste de espessura cria profundidade sem sombra e conta a ideia sem explicação. Pede cuidado com o traço fino, que some abaixo de 32 px: precisa de versão reduzida monolinha. O contraste também se afasta do Montserrat monolinha do nome.'),
 ('D2', 'D', 'Abraço caligráfico', 'A espessura acompanha a direção do traço, como uma pena a 45°.',
  'A modulação contínua engrossa o alto do lóbulo menor e lembra uma sombra projetada, um efeito que o briefing proíbe. Menos controlado que o D1. Descartado.'),
]
FIN = [('C2', True), ('D1', False), ('A1', False)]

def svgtag(k, size, fg='#111', bg=None):
    rect = f'<rect width="100" height="100" fill="{bg}"/>' if bg else ''
    return f'<svg viewBox="0 0 100 100" width="{size}" height="{size}" role="img" aria-label="Esboço {k}">{rect}<path d="{inner(k)}" fill="{fg}"/></svg>'

cards = []
for i, (k, dirc, nome, conceito, critica) in enumerate(E, 1):
    cards.append(f'''
  <article class="esboco" id="e-{k}">
    <div class="pranchinha">{svgtag(k, 260)}</div>
    <div class="miudos" aria-label="Teste de tamanho">{svgtag(k, 16)}{svgtag(k, 24)}{svgtag(k, 48)}<span>16 · 24 · 48 px</span></div>
    <p class="num">{i:02d} <span>{k}</span></p>
    <h3>{html.escape(nome)}</h3>
    <p class="conceito">{html.escape(conceito)}</p>
    <p class="critica"><strong>Autocrítica.</strong> {html.escape(critica)}</p>
  </article>''')

fins = []
for k, rec in FIN:
    nome = [e for e in E if e[0] == k][0][2]
    fins.append(f'''<figure class="finalista{' rec' if rec else ''}">{svgtag(k, 200)}<figcaption>{k} · {html.escape(nome)}{'<em>recomendado</em>' if rec else ''}</figcaption></figure>''')

doc = f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Exploração do símbolo · Daniela Gorjão Cardiologia</title>
<style>
@font-face {{ font-family: "Montserrat"; src: url("../tools/fonts/Montserrat[wght].ttf") format("truetype"); font-weight: 100 900; }}
:root {{ --verde: #0E3935; --taupe: #A28D7C; --taupe-texto: #6F5D4F; --marfim: #F4EFE8; --tinta: #1B1B1B; }}
* {{ box-sizing: border-box; }}
body {{ margin: 0; font-family: "Montserrat", sans-serif; color: var(--tinta); background: var(--marfim); line-height: 1.55; }}
header {{ padding: 72px 6vw 40px; max-width: 1280px; margin: 0 auto; }}
header p.kicker {{ font-size: 13px; letter-spacing: .08em; color: var(--taupe-texto); margin: 0 0 18px; }}
h1 {{ font-weight: 400; font-size: clamp(30px, 4vw, 48px); line-height: 1.12; color: var(--verde); margin: 0 0 20px; max-width: 18ch; }}
header .intro {{ max-width: 62ch; font-size: 16px; }}
main {{ max-width: 1280px; margin: 0 auto; padding: 0 6vw 96px; }}
h2 {{ font-weight: 500; font-size: 22px; color: var(--verde); margin: 64px 0 8px; }}
.regras {{ max-width: 70ch; font-size: 15px; }}
.grade {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 40px 28px; margin-top: 28px; }}
.esboco .pranchinha {{ background: #fff; display: grid; place-items: center; aspect-ratio: 1; }}
.esboco .pranchinha svg {{ width: 82%; height: auto; }}
.miudos {{ display: flex; align-items: flex-end; gap: 10px; background: #fff; padding: 10px 12px; border-top: 1px solid var(--marfim); }}
.miudos span {{ margin-left: auto; font-size: 11px; color: var(--taupe-texto); }}
.num {{ font-size: 13px; color: var(--taupe-texto); margin: 16px 0 2px; font-variant-numeric: tabular-nums; }}
.num span {{ color: var(--verde); font-weight: 600; margin-left: 6px; }}
.esboco h3 {{ font-weight: 600; font-size: 17px; margin: 0 0 6px; color: var(--verde); }}
.conceito {{ font-size: 14px; margin: 0 0 10px; }}
.critica {{ font-size: 14px; margin: 0; color: #3a3a3a; }}
.finalistas {{ display: flex; flex-wrap: wrap; gap: 28px; margin-top: 24px; }}
.finalista {{ margin: 0; background: #fff; padding: 28px 28px 18px; }}
.finalista.rec {{ outline: 2px solid var(--verde); outline-offset: -2px; }}
.finalista figcaption {{ font-size: 14px; margin-top: 12px; color: var(--verde); font-weight: 500; }}
.finalista em {{ font-style: normal; display: block; font-size: 12px; color: var(--taupe-texto); font-weight: 400; }}
.texto {{ max-width: 68ch; font-size: 15px; }}
.rodadas {{ display: grid; gap: 18px; margin-top: 18px; }}
.rodadas img {{ width: 100%; height: auto; background: #fff; }}
.rodadas figcaption {{ font-size: 13px; color: var(--taupe-texto); }}
footer {{ max-width: 1280px; margin: 0 auto; padding: 0 6vw 48px; font-size: 13px; color: var(--taupe-texto); }}
@media (max-width: 600px) {{ header {{ padding-top: 48px; }} .finalista {{ width: 100%; }} .finalista svg {{ width: 100%; height: auto; }} }}
</style>
</head>
<body>
<header>
  <p class="kicker">Daniela Gorjão · Cardiologia · Fase 2</p>
  <h1>Oito caminhos para um coração que se lê em dois segundos</h1>
  <p class="intro">Quatro direções, duas variações cada, todas na mesma grade de 100 por 100 unidades, em preto sobre branco e na mesma escala. Abaixo de cada esboço, o teste em 16, 24 e 48 px e a minha crítica sem filtro.</p>
</header>
<main>
  <h2>Regras que saíram das rodadas anteriores</h2>
  <p class="regras">Nenhum traço desce do entalhe pelo eixo central: em todas as tentativas isso foi lido como coração partido. A ponta inferior fica sempre definida, porque é ela que garante a leitura. A espessura base é 4,6 unidades, próxima da haste do Montserrat 400 na escala da assinatura. Cada cruzamento tem dono: o traço de cima passa inteiro e o de baixo ganha um respiro.</p>

  <h2>Esboços</h2>
  <div class="grade">{''.join(cards)}
  </div>

  <h2>Finalistas</h2>
  <div class="finalistas">{''.join(fins)}</div>
  <div class="texto">
    <p><strong>Recomendo o C2, Arco aórtico.</strong> É o único que reúne leitura imediata, um conceito com raiz anatômica e um desenho que sobrevive em 16 px sem versão simplificada. O gesto único conversa com o Montserrat monolinha do nome, o que mantém a assinatura atual coerente. No refinamento quero trazer dele o encaixe do C1, de forma discreta, e afastar a proporção dos lóbulos da referência 03.</p>
    <p><strong>D1, Abraço</strong>, é a alternativa mais editorial. Tem a ideia mais fácil de contar (quem cuida envolve quem é cuidado), mas pede uma versão monolinha para tamanhos pequenos e introduz um contraste de espessura que o nome não tem.</p>
    <p><strong>A1, Monograma G</strong>, é a escolha mais tipográfica: amarra o símbolo ao G de GORJÃO. Fica atrás porque usa o mesmo método da referência 05 e deixa o D de fora.</p>
  </div>

  <h2>Rodadas anteriores</h2>
  <div class="rodadas">
    <figure><img src="rodadas/rodada-1.png" width="1200" height="720" alt="Rodada 1: oito esboços com traço grosso"><figcaption>Rodada 1. Traço com o dobro da haste das letras; linhas no eixo central lidas como rachadura.</figcaption></figure>
    <figure><img src="rodadas/rodada-2.png" width="1200" height="720" alt="Rodada 2: esboços com traço mais leve"><figcaption>Rodada 2. Peso corrigido; cruzamentos pequenos demais e modulação com cara de sombra.</figcaption></figure>
    <figure><img src="rodadas/rodada-3.png" width="1200" height="720" alt="Rodada 3: esboços com laço em forma de gota"><figcaption>Rodada 3. Laço interno lido como gota de sangue; quina nos lóbulos por erro no sinalizador de arco.</figcaption></figure>
  </div>
</main>
<footer>Esboços desenhados em código (SVG) a partir de círculos, tangentes e arcos documentados em exploracao/gerar.py.</footer>
</body>
</html>
'''
open(os.path.join(H, 'exploracao.html'), 'w').write(doc)
print('ok')
