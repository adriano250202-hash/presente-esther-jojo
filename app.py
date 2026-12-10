import socket
from flask import Flask, render_template
from personagens.josuke import JosukeHigashikata
from personagens.familia_joestar import FamiliaJoestarRecompensa

app = Flask(__name__)

def obter_ip_local() -> str:
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
    except Exception:
        ip = "127.0.0.1"
    finally:
        s.close()
    return ip

@app.route("/")
def index():
    josuke = JosukeHigashikata()
    familia = FamiliaJoestarRecompensa()

    dados_pagina = {
        "titulo_aba": "Para Esther | Fim de Ano",
        "nome_dela": "Esther",
        "subtitulo": "De Morioh-cho para o nosso fim de ano.",
        "ano_atual": "2026",
        "proximo_ano": "2027",
        "personagem": {
            "nome": josuke.nome,
            "stand": josuke.stand,
            "parte": josuke.parte,
            "frase": josuke.frase_efeito,
            "svg": josuke.renderizar_svg()
        },
        "recompensa_svg": familia.renderizar_svg(),
        "carta_paragrafos": [
            "O amor é paciente, o amor é bondoso. Não inveja, não se vangloria, não se orgulha. Não maltrata, não procura os próprios interesses, não se ira, não guarda rancor. O amor não se alegra com a injustiça, mas se alegra com a verdade. Tudo sofre, tudo crê, tudo espera, tudo suporta. (1 Coríntios 13:4-7)",
            "Minha nobre senhora, há quem diga que o amor é coisa frágil, feita de suspiros passageiros e promessas de salão. Eu, porém, prefiro enxergá-lo com a solidez de um diamante — um Crazy Diamond, inquebrável diante das intempéries dos dias e dotado do poder mais raro que existe: o de restaurar tudo o que o cansaço do mundo tenta quebrar.",
            "Assim como Josuke protege Morioh com um coração de ouro sob a pose de rebelde, encontrei na vossa companhia um refúgio que tudo crê, tudo espera e tudo suporta. Não há capricho do destino nem distância que abale o que construímos juntos. Hoje, neste espetáculo, enquanto as cortinas se abriam diante dos nossos olhos, a minha maior admiração continua pertencendo a vossa mercê.",
            "Com toda a devoção deste vosso cavalheiro, eu te amo — e este sentimento, tal como o verdadeiro diamante, jamais há de se quebrar."
        ]
    }

    return render_template("index.html", dados=dados_pagina)

if __name__ == "__main__":
    ip_local = obter_ip_local()
    print("\n" + "=" * 54)
    print(f"  PC:      http://127.0.0.1:5000")
    print(f"  CELULAR: http://{ip_local}:5000  (mesmo Wi-Fi)")
    print("=" * 54 + "\n")
    app.run(host="0.0.0.0", port=5000, debug=True)