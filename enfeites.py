"""Ícones, ilustrações e diagramas dos livros. Só ilustra; não muda regra.

Os diagramas repetem números que já estão no texto: mudou a regra, mude aqui.
"""
import pathlib
import re

from icones_itens import nos_titulos, por_nas_tabelas

RAIZ = pathlib.Path(__file__).parent

# ---- ícones (traço, 24x24, cor do tema) -----------------------------------
_I = {
    "elmo": "M5 20v-8a7 7 0 0 1 14 0v8h-4v-6h-6v6H5M12 5V2M8 2h8",
    "dado": "M12 2 21 7v10l-9 5-9-5V7zM12 2 7 14h10zM3 7l4 7-4 3M21 7l-4 7 4 3M7 14l5 8 5-8",
    "pessoa": "M12 3a4 4 0 1 1 0 8 4 4 0 0 1 0-8M4 21c1-5 4-8 8-8s7 3 8 8",
    "anfora": "M9 3h6M10 3v4c-4 2-4 10 0 14h4c4-4 4-12 0-14V3M10 8C6 6 5 9 7 12M14 8c4-2 5 1 3 4",
    "espadas": "M4 4l12 12M4 4h4M4 4v4M20 4 8 16M20 4h-4M20 4v4M13 19l6-6M5 13l6 6M17 17l3 3M7 17l-3 3",
    "olho": "M2 12s4-6 10-6 10 6 10 6-4 6-10 6-10-6-10-6M12 9a3 3 0 1 1 0 6 3 3 0 0 1 0-6",
    "raio": "M13 2 4 14h7l-1 8 10-13h-7z",
    "fogo": "M12 22c-4 0-7-3-7-7 0-3 2-5 4-8 0 3 1 4 2 4 0-4 1-6 3-9 0 4 5 7 5 13 0 4-3 7-7 7",
    "escada": "M3 21h5v-5h4v-5h4V6h5M3 21h18",
    "pergaminho": "M6 4h12v14a3 3 0 0 1-3 3H6a3 3 0 0 1-3-3h12M6 4v11M9 8h6M9 12h6",
    "coroa": "M3 18h18M4 18 3 7l5 4 4-7 4 7 5-4-1 11",
    "lira": "M7 3c-4 4-3 13 5 13s9-9 5-13M9 6v10M12 6v10M15 6v10M9 21h6M12 16v5M7 6h10",
    "lupa": "M10 3a7 7 0 1 1 0 14 7 7 0 0 1 0-14M15 15l6 6",
    "pata": "M12 12c3 0 6 4 6 6s-2 3-6 2c-4 1-6 0-6-2s3-6 6-6M5 8a2 2 0 1 0 .1 0M9 4a2 2 0 1 0 .1 0M15 4a2 2 0 1 0 .1 0M19 8a2 2 0 1 0 .1 0",
    "lua": "M15 3a9 9 0 1 0 6 13 8 8 0 0 1-6-13",
    "balanca": "M12 3v18M6 21h12M4 7h16M4 7l-3 7h6zM20 7l-3 7h6z",
}


def icone(nome):
    return (f'<svg class="ico" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
            f'<path d="{_I[nome]}"/></svg>')


# ---- diagramas (HTML/CSS: acompanham o tema claro e escuro) ----------------
def fluxo(passos, legenda):
    itens = "".join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in passos)
    return f'<figure class="diag"><ol class="fluxo">{itens}</ol><figcaption>{legenda}</figcaption></figure>'


def escada(degraus, legenda):
    itens = "".join(
        f'<li style="--n:{i}"><b>{n}</b><span>{t}</span></li>' for i, (n, t) in enumerate(degraus))
    return f'<figure class="diag"><ol class="escada">{itens}</ol><figcaption>{legenda}</figcaption></figure>'


def arte(nome, alt, legenda):
    if not (RAIZ / "imagens" / "arte" / f"{nome}.webp").exists():
        return ""
    return (f'<figure class="arte"><img src="imagens/arte/{nome}.webp" width="900" height="600" '
            f'loading="lazy" alt="{alt}">'
            + (f'<figcaption>{legenda}</figcaption>' if legenda else "") + '</figure>')


# ---- o que entra depois de cada título ------------------------------------
# chave: (livro, começo do título sem o número) -> (ícone, blocos)
def mapa():
    return {
        "livro-do-jogador.html": {
            "Antes de tudo": ("elmo", arte("jog-linhagem", "Um jovem semideus vê no escudo de bronze uma silhueta divina", "O sangue responde antes de você.")),
            "Como se joga": ("dado", fluxo([("1d20", "role"), ("+ atributo", "e proficiência"), ("contra", "CD, DEF ou defesa passiva"), ("14 +", "atributo + proficiência = defesa")], "Quem causa o efeito é quem rola.")
                             + fluxo([("PV", "descanso longo devolve metade"), ("SP · Vigor", "voltam em uma hora"), ("MP · Mana", "só dormindo")], "Três reservas, três ritmos.")),
            "Criação de personagem": ("pessoa", fluxo([("1", "Atributos"), ("2", "Conceito mortal"), ("3", "Húbris"), ("4", "Classe"), ("5", "Perícias"), ("6", "Parente divino"), ("7", "Finalização")], "As sete etapas, nesta ordem.")),
            "Equipamento e itens": ("anfora", arte("jog-itens", "Um jovem forja uma lâmina de bronze numa oficina", "Toda lâmina tem uma história.")),
            "Combate": ("espadas", arte("jog-combate", "Dois semideuses enfrentam uma serpente de três cabeças", "Curto, letal e cheio de decisão.")
                        + fluxo([("Iniciativa", "1d20 + DES"), ("Movimento", "9 metros"), ("Ação", "o principal"), ("Bônus", "se algo conceder"), ("Reação", "fora do turno")], "O seu turno.")),
            "Condições": ("olho", ""),
            "Criação de habilidades": ("raio", arte("jog-poderes", "Água, raio e fogo se juntam na mão de um semideus", "O motor dá forma ao que você herdou.")),
            "Entre aventuras": ("fogo", arte("jog-descanso", "Semideuses descansam ao redor de uma fogueira num terraço", "É aqui que se vira alguém.")),
            "Subir de nível": ("escada", ""),
            "Uma ficha pronta": ("pergaminho", ""),
            "A mesa acontecendo": ("lira", ""),
        },
        "guia.html": {
            "O que o Mestre faz": ("coroa", arte("gui-mesa", "Um mentor centauro abre o mapa da cidade diante de três heróis", "A mesa começa com um mapa e um problema.")),
            "Pedir testes": ("dado", ""),
            "Uma história que prende": ("lira", ""),
            "Da one-shot à campanha": ("escada", fluxo([("One-shot", "1 sessão de 3 a 5 horas"), ("Arco curto", "3 a 6 sessões"), ("Campanha longa", "meses")], "Comece pequeno.")),
            "Gente": ("pessoa", ""),
            "Cenas de investigação": ("lupa", arte("gui-investigacao", "Uma semideusa examina marcas de garra na parede de um museu", "A pista principal nunca pede teste.")),
            "Cenas de combate": ("espadas", ""),
            "O mundo resiste": ("balanca", arte("gui-mortal", "Um ciclope de capa de chuva espera o ônibus numa avenida cheia", "Os mortais veem o que conseguem.")),
            "Perigos": ("fogo", ""),
            "Ritmo e recompensa": ("anfora", ""),
        },
        "bestiario.html": {
            "Parte I —": ("escada", arte("bes-kleos", "Um herói com escudo diante de monstros cada vez maiores", "Kleos mede o que a morte da criatura significa.")),
            "O que é Kleos": ("coroa", ""),
            "Os onze degraus": ("escada", escada(list(enumerate(["Rumor", "Boato", "Conto", "Façanha", "Feito", "Canção", "Lenda", "Mito", "Epopeia", "Teomaquia", "Cataclisma"], 1)), "A Escala de Kleos.")),
            "Parte II —": ("raio", arte("bes-forja", "Um bestiário de bronze aberto entre chifres, escamas e esboços", "Todo monstro é montado peça por peça.")),
            "Parte III —": ("pata", arte("bes-menores", "Harpias e um escorpião gigante saem do túnel do metrô", "Do rumor ao feito.")),
            "Parte IV —": ("pata", arte("bes-maiores", "Uma hidra enrolada numa ponte sobre a rodovia", "Da canção ao cataclisma.")),
            "Parte V —": ("pata", arte("bes-fera", "Um semideus toca a testa de um grifo ferido", "Nem toda luta termina em morte.")),
            "Poupar, Provar, Selar": ("balanca", fluxo([("Poupar", "viva, abaixo de metade dos PV"), ("Provar", "CD 10 + 3 por Kleos"), ("Selar", "Interlúdio · CD 10 + 2 por Kleos")], "O caminho da doma.")),
        },
        "grimorio.html": {
            "O que é a Névoa": ("lua", arte("gri-nevoa", "A névoa prateada faz um monstro parecer um caminhão de entregas", "A Névoa não esconde: convence.")),
            "Iniciação": ("fogo", ""),
            "O Repositório e as Fórmulas": ("pergaminho", ""),
            "Conjuração": ("raio", arte("gri-ritual", "Uma jovem ajoelhada num círculo de giz com velas e chaves de bronze", "Magia se aprende.")),
            "Descrença": ("olho", arte("gri-descrenca", "Um homem de terno encara um centauro que se desfaz em névoa", "Quem duvida, atravessa.")
                          + fluxo([("Motivo", "estudar, tocar, sofrer ou contradizer"), ("Teste", "Investigação contra a CD, ou Fórmula contra a Vontade"), ("Vestida", "a criação fica translúcida"), ("Densa", "enfraquece pela metade")], "Cada criatura testa por si.")),
            "As cinco Vias": ("escada", ""),
            "Fórmulas iniciais": ("pergaminho", ""),
            "Criando novas Fórmulas": ("raio", ""),
            "Como se aprende": ("lira", ""),
            "Limites gerais": ("balanca", ""),
        },
    }


CSS = """
/* ---- enfeites: ícones, artes e diagramas ---- */
svg.ico{width:.9em;height:.9em;margin-right:.45em;vertical-align:-.06em;fill:none;stroke:var(--acento);stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}
figure.arte{margin:1.6rem auto;text-align:center;break-inside:avoid}
figure.arte img{display:block;width:100%;max-width:30rem;height:auto;margin:0 auto}
figure.arte figcaption,figure.diag figcaption{margin-top:.5rem;font-style:italic;font-size:.85em;color:var(--texto-suave);text-align:center}
figure.diag{margin:1.4rem 0;break-inside:avoid}
ol.fluxo{display:flex;flex-wrap:wrap;gap:.5rem;justify-content:center;list-style:none;margin:0;padding:0}
ol.fluxo li{flex:1 1 7rem;max-width:11rem;margin:0;padding:.55rem .6rem;text-align:center;border:1px solid var(--borda-forte);border-top:3px solid var(--acento);border-radius:6px;background:var(--acento-fraco)}
ol.fluxo b,ol.escada b{display:block;font-family:var(--serifa-titulo)}
ol.fluxo span{display:block;font:.78em/1.35 var(--sans)}
ol.escada{list-style:none;margin:0;padding:0}
ol.escada li{display:flex;gap:.7rem;align-items:center;width:calc(36% + var(--n) * 6.4%);margin:.2rem 0;padding:.2rem .7rem;border-radius:0 6px 6px 0;border-left:4px solid var(--acento);background:var(--acento-fraco);font:.85em var(--sans)}
ol.escada b{min-width:1.6em}
/* tabelas comuns: moldura, faixa de título e linhas alternadas */
.capitulo table:not([data-cartas]){border-collapse:separate;border-spacing:0;border:1px solid var(--borda-forte);border-radius:12px;overflow:hidden;box-shadow:0 6px 18px rgba(0,0,0,.14)}
.capitulo table:not([data-cartas]) th{background:linear-gradient(180deg,#8f2e12,#6b210d);color:#fbe3b4;padding:.65rem .75rem;border-bottom:2px solid var(--bronze)}
.capitulo table:not([data-cartas]) td{padding:.55rem .75rem}
.capitulo table:not([data-cartas]) tbody tr:nth-child(even){background:var(--acento-fraco)}
.capitulo table:not([data-cartas]) tbody tr:last-child td{border-bottom:0}
/* itens: um quadrinho para cada */
table[data-cartas],table[data-cartas] tbody{display:block;width:100%}
table[data-cartas] thead{display:none}
table[data-cartas] tbody{display:grid;grid-template-columns:repeat(auto-fill,minmax(12rem,1fr));gap:.8rem}
table[data-cartas] tr{display:flex;flex-direction:column;padding:.9rem .8rem .7rem;border:1px solid var(--borda-forte);border-radius:14px;background:linear-gradient(180deg,var(--acento-fraco),transparent 55%);box-shadow:inset 0 0 0 3px var(--papel),inset 0 0 0 4px var(--borda),0 6px 16px rgba(0,0,0,.14);break-inside:avoid;transition:transform .2s,border-color .2s}
table[data-cartas] tr:hover{transform:translateY(-4px);border-color:var(--acento)}
table[data-cartas] td{display:flex;justify-content:space-between;align-items:baseline;gap:.6rem;padding:.22rem 0;border:0;border-top:1px dashed var(--borda);text-align:right;font:.8rem/1.35 var(--sans);overflow-wrap:normal}
table[data-cartas] td::before{content:attr(data-l);font:700 .6rem var(--sans);letter-spacing:.1em;text-transform:uppercase;color:var(--texto-suave);text-align:left}
table[data-cartas] td[data-longo]{display:block;text-align:left}
table[data-cartas] td[data-longo]::before{display:block;margin-bottom:.1rem}
table[data-cartas] td:first-child{display:block;border:0;text-align:center;font:700 1rem/1.25 var(--serifa-titulo);padding-bottom:.6rem}
table[data-cartas] td:first-child::before{display:none}
svg.item{display:block;width:4.2rem;height:4.2rem;margin:0 auto .5rem;padding:.6rem;border-radius:14px;border:2px solid var(--bronze);background:radial-gradient(circle at 50% 35%,#3a1d12,#17100d);fill:#f2b765}
/* o que o item faz, antes de tudo */
table[data-cartas] td:first-child{order:-2}
table[data-cartas] td:nth-child(n){width:auto}
table[data-cartas] td[data-efeito]{order:-1;display:block;text-align:left;margin-bottom:.5rem;padding:.6rem .65rem;border:1px solid var(--bronze);border-left:4px solid var(--acento);border-radius:8px;background:var(--acento-fraco);font-size:.86rem}
table[data-cartas] td[data-efeito]::before{display:block;margin-bottom:.25rem;color:var(--acento)}
table[data-cartas] td[data-efeito] .k{color:var(--acento);font-weight:800}
.selos{display:flex;flex-wrap:wrap;gap:.3rem;margin-bottom:.35rem}
.selo{padding:.2rem .5rem;border-radius:99px;font:800 .76rem/1.3 var(--sans);color:#fff}
.selo.pv{background:#b32d25}.selo.sp{background:#8a5a0c}.selo.mp{background:#35539e}.selo.cura{background:#24693f}.selo.def{background:#44596a}.selo.atk{background:#9c3d14}.selo.mov{background:#5b4a8a}
table[data-cartas] td[data-l="Dano"],table[data-cartas] td[data-l="DEF"]{order:-1;justify-content:center;align-items:center;margin-bottom:.45rem;padding:.35rem;border:0;border-radius:8px;background:#9c3d14;color:#fff;font:800 1.25rem var(--sans)}
table[data-cartas] td[data-l="DEF"]{background:#44596a}
table[data-cartas] td[data-l="Dano"]::before,table[data-cartas] td[data-l="DEF"]::before{color:#ffe7c2}
svg.brasao{width:2.6rem;height:2.6rem;margin-right:.6rem;padding:.35rem;vertical-align:-.8rem;border-radius:10px;border:2px solid var(--bronze);background:radial-gradient(circle at 50% 35%,#3a1d12,#17100d);fill:#f2b765}
.credito{text-align:center;font-size:.75em;color:var(--texto-suave);padding:0 1rem}
"""


CLASSES = [
    ("Guardião", "cls-guardiao", "Uma guardiã finca o escudo de bronze diante de um amigo"),
    ("Furioso", "cls-furioso", "Uma furiosa salta girando um machado de duas lâminas"),
    ("Oráculo", "cls-oraculo", "Um oráculo segura uma tigela de luz cercado por fios dourados"),
]


CREDITO = ('<p class="credito">Ícones: <a href="https://game-icons.net">game-icons.net</a> '
           '(Lorc, Delapouite e outros), CC BY 3.0.</p>')


def enfeitar(html, pagina):
    """Põe o ícone no título e os blocos logo depois da abertura do capítulo."""
    usados = set()
    itens = mapa().get(pagina, {})

    def chave_de(texto):
        limpo = re.sub(r"^\d+\.\s*", "", re.sub(r"<[^>]+>", "", texto).strip())
        return next((k for k in itens if limpo.startswith(k) and k not in usados), None)

    saida, fim = [], 0
    for m in re.finditer(r"(<h2[^>]*>)(.*?)</h2>", html, re.S):
        k = chave_de(m.group(2))
        if not k:
            continue
        usados.add(k)
        nome, blocos = itens[k]
        # abertura escrita à mão: <h2/> <p>subtítulo</p> </div> — os blocos vão depois dela
        ab = re.compile(r"\s*<p>(?:(?!</p>).)*</p>\s*</div>", re.S).match(html, m.end())
        corte = ab.end() if ab else m.end()
        saida += [html[fim:m.start()], m.group(1), icone(nome), m.group(2), "</h2>",
                  html[m.end():corte], blocos]
        fim = corte
    saida.append(html[fim:])
    faltam = set(itens) - usados
    if faltam:
        raise SystemExit(f"{pagina}: títulos não encontrados para enfeitar: {sorted(faltam)}")
    final = "".join(saida)
    if pagina != "ficha.html":
        final = nos_titulos(por_nas_tabelas(final, exigir=pagina == "livro-do-jogador.html"))
        if pagina != "livro-do-jogador.html" and ('<svg class="item"' in final or '<svg class="brasao"' in final):
            final += CREDITO
    if pagina == "livro-do-jogador.html":
        final += CREDITO
        for nome, arq, alt in CLASSES:
            final, n = re.subn(rf'(>{nome}</h3>\s*</div>)',
                               lambda m: m.group(1) + arte(arq, alt, ""), final, count=1)
            if not n:
                raise SystemExit(f"{pagina}: classe {nome} não encontrada")
    return final
