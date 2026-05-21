#pgzero
"""
main.py
-------
Arquivo principal do PgZero.

Fluxo das telas:
1. Cena de abertura animada.
2. Menu principal.
3. Jogo.
4. Cena final animada.

Este arquivo é o único que usa diretamente os nomes que o PgZero cria
em tempo de execução, como screen, keyboard, Actor, animate e music.
"""

import sys

from cenas import CenaAbertura, CenaFim, CenaFimSalvamento
from ciclo import CicloJogo
from menu import MenuPrincipal

TITLE = "Labirinto militar"
WIDTH = 400
HEIGHT = 400
FPS = 60

estado = "abertura"

abertura = CenaAbertura()
menu = MenuPrincipal()
jogo = None
fim = None
musica_iniciada = False


def nome_da_tecla(key):
    """
    Transforma a tecla recebida pelo PgZero em texto simples.
    Assim, os outros arquivos não precisam importar nada do PgZero.
    """

    texto = str(key).lower()

    if "up" in texto:
        return "cima"
    if "down" in texto:
        return "baixo"
    if "left" in texto:
        return "esquerda"
    if "right" in texto:
        return "direita"
    if "space" in texto:
        return "espaco"
    if "return" in texto or "enter" in texto:
        return "enter"
    if "escape" in texto or "esc" in texto:
        return "escape"

    try:
        codigo = int(key)
    except Exception:
        codigo = None

    codigos = {
        1073741906: "cima",
        1073741905: "baixo",
        1073741904: "esquerda",
        1073741903: "direita",
        32: "espaco",
        13: "enter",
        27: "escape",
        114: "r",
        109: "m",
    }

    if codigo in codigos:
        return codigos[codigo]

    if texto == "r" or texto.endswith(".r"):
        return "r"
    if texto == "m" or texto.endswith(".m"):
        return "m"

    return texto


def garantir_musica():
    """
    Toca a música em looping.

    No PgZero, os arquivos de música devem ficar na pasta music/.
    O arquivo music/militar.mp3 é chamado apenas como "militar".
    """

    global musica_iniciada

    if musica_iniciada:
        return

    try:
        music.set_volume(0.45)  # type: ignore[name-defined]
        music.play("militar")  # type: ignore[name-defined]
        musica_iniciada = True
    except Exception:
        # Se a máquina não conseguir tocar MP3, o jogo continua funcionando.
        musica_iniciada = True


def iniciar_abertura():
    global estado, abertura
    abertura = CenaAbertura()
    estado = "abertura"


def iniciar_menu():
    global estado, menu
    menu = MenuPrincipal()
    estado = "menu"


def iniciar_jogo():
    global estado, jogo

    jogo = CicloJogo(Actor, animate)  # type: ignore[name-defined]
    estado = "jogo"


def iniciar_fase2(kits_coletados):
    global estado, jogo

    jogo = CicloJogo(Actor, animate, fase=2, kits_iniciais=kits_coletados)  # type: ignore[name-defined]
    estado = "jogo"


def iniciar_fim(pontos, total_itens):
    global estado, fim
    fim = CenaFim(pontos=pontos, total_itens=total_itens)
    estado = "fim"


def iniciar_fim_salvamento(kits_usados):
    global estado, fim
    fim = CenaFimSalvamento(kits_usados)
    estado = "fim"


def draw():
    if estado == "abertura":
        abertura.draw(screen)  # type: ignore[name-defined]

    elif estado == "menu":
        menu.draw(screen)  # type: ignore[name-defined]

    elif estado == "jogo":
        jogo.draw(screen)  # type: ignore[name-defined]

    elif estado == "fim":
        fim.draw(screen)  # type: ignore[name-defined]


def update():
    garantir_musica()

    if estado == "abertura":
        resultado = abertura.update()
        if resultado == "terminou":
            iniciar_menu()

    elif estado == "menu":
        menu.update()

    elif estado == "jogo":
        resultado = jogo.update(keyboard)  # type: ignore[name-defined]
        if resultado == "fase1_completa":
            iniciar_fase2(jogo.pontos)

        elif resultado == "venceu":
            iniciar_fim_salvamento(jogo.total_itens)

    elif estado == "fim":
        fim.update()


def on_key_down(key):
    tecla = nome_da_tecla(key)

    if estado == "abertura":
        acao = abertura.on_key_down(tecla)
        if acao == "pular":
            iniciar_menu()

    elif estado == "menu":
        acao = menu.on_key_down(tecla)

        if acao == "iniciar":
            iniciar_jogo()

        elif acao == "sair":
            sys.exit()

    elif estado == "jogo":
        acao = jogo.on_key_down(tecla)
        if acao == "menu":
            iniciar_menu()

    elif estado == "fim":
        acao = fim.on_key_down(tecla)

        if acao == "reiniciar":
            iniciar_jogo()

        elif acao == "menu":
            iniciar_menu()

    if tecla == "escape" and estado != "menu":
        iniciar_menu()
