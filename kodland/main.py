#pgzero
"""
Labirinto militar - versao unica simplificada para Kodland.

Sem imports.
Sem musica.
Sem Rect.
Sem f-strings.

Os sprites devem ficar na mesma pasta que este main.py.
"""

TITLE = "Labirinto militar"
WIDTH = 400
HEIGHT = 400
FPS = 60

TILE = 40
COLUNAS = 10
LINHAS = 10


def preencher_retangulo(x, y, largura, altura, cor):
    for i in range(altura):
        screen.draw.line((x, y + i), (x + largura, y + i), cor)


def contornar_retangulo(x, y, largura, altura, cor):
    screen.draw.line((x, y), (x + largura, y), cor)
    screen.draw.line((x, y + altura), (x + largura, y + altura), cor)
    screen.draw.line((x, y), (x, y + altura), cor)
    screen.draw.line((x + largura, y), (x + largura, y + altura), cor)


def tentar_blit(nome_imagem, posicao):
    try:
        screen.blit(nome_imagem, posicao)
        return True
    except Exception:
        return False


def desenhar_tile_terra(x, y):
    if tentar_blit("tile_terra", (x, y)):
        return

    preencher_retangulo(x, y, TILE, TILE, (120, 92, 55))
    contornar_retangulo(x, y, TILE, TILE, (95, 70, 42))

    if (x + y) % 80 == 0:
        screen.draw.line((x + 8, y + 28), (x + 16, y + 24), (145, 110, 65))
        screen.draw.line((x + 22, y + 30), (x + 30, y + 25), (145, 110, 65))


def desenhar_objeto(letra, x, y):
    nomes = {
        "T": "obj_arvore",
        "B": "obj_barril",
        "S": "obj_stop",
        "K": "obj_medkit",
        "H": "obj_heliponto",
    }

    if letra in nomes:
        if tentar_blit(nomes[letra], (x, y)):
            return

    centro_x = x + TILE // 2
    centro_y = y + TILE // 2

    if letra == "T":
        preencher_retangulo(x + 17, y + 22, 7, 18, (90, 58, 30))
        screen.draw.filled_circle((centro_x, y + 16), 15, (28, 95, 35))
        screen.draw.filled_circle((centro_x - 8, y + 21), 12, (22, 78, 30))
        screen.draw.filled_circle((centro_x + 8, y + 22), 12, (24, 84, 32))

    elif letra == "B":
        preencher_retangulo(x + 10, y + 7, 20, 28, (145, 60, 35))
        contornar_retangulo(x + 10, y + 7, 20, 28, (75, 35, 25))
        screen.draw.line((x + 10, y + 15), (x + 30, y + 15), (220, 125, 70))
        screen.draw.line((x + 10, y + 28), (x + 30, y + 28), (220, 125, 70))

    elif letra == "S":
        screen.draw.filled_circle((centro_x, centro_y - 2), 15, (185, 30, 30))
        screen.draw.circle((centro_x, centro_y - 2), 15, (245, 245, 245))
        screen.draw.text("PARE", center=(centro_x, centro_y - 3), fontsize=10, color="white")

    elif letra == "K":
        preencher_retangulo(x + 7, y + 9, 26, 22, (238, 238, 232))
        contornar_retangulo(x + 7, y + 9, 26, 22, (80, 80, 80))
        preencher_retangulo(x + 18, y + 13, 4, 14, (205, 38, 35))
        preencher_retangulo(x + 13, y + 18, 14, 4, (205, 38, 35))

    elif letra == "H":
        screen.draw.filled_circle((centro_x, centro_y), 17, (70, 70, 70))
        screen.draw.circle((centro_x, centro_y), 17, (230, 230, 230))
        screen.draw.text("H", center=(centro_x, centro_y - 1), fontsize=26, color="white")


def desenhar_soldado_simples(x, y, direcao, frame):
    centro_x = int(x)
    centro_y = int(y)

    perna = 2
    if frame % 2 == 1:
        perna = -2

    screen.draw.filled_circle((centro_x, centro_y - 12), 10, (78, 100, 48))
    preencher_retangulo(centro_x - 9, centro_y - 2, 18, 22, (66, 92, 45))
    preencher_retangulo(centro_x - 12, centro_y + 18, 9, 13 + perna, (42, 58, 35))
    preencher_retangulo(centro_x + 3, centro_y + 18, 9, 13 - perna, (42, 58, 35))

    if direcao == "cima":
        preencher_retangulo(centro_x - 6, centro_y - 18, 12, 5, (40, 55, 30))
    elif direcao == "esquerda":
        screen.draw.filled_circle((centro_x - 6, centro_y - 10), 3, (20, 20, 20))
    elif direcao == "direita":
        screen.draw.filled_circle((centro_x + 6, centro_y - 10), 3, (20, 20, 20))
    else:
        screen.draw.filled_circle((centro_x - 4, centro_y - 10), 2, (20, 20, 20))
        screen.draw.filled_circle((centro_x + 4, centro_y - 10), 2, (20, 20, 20))


teclas_anteriores = set()
teclas_atuais = set()
teclas_novas = set()


def testar_tecla(nome):
    try:
        valor = getattr(keyboard, nome)
        if valor:
            return True
    except Exception:
        pass

    return False


def atualizar_teclado():
    global teclas_anteriores, teclas_atuais, teclas_novas

    novas = set()

    if testar_tecla("up") or testar_tecla("w"):
        novas.add("cima")
    if testar_tecla("down") or testar_tecla("s"):
        novas.add("baixo")
    if testar_tecla("left") or testar_tecla("a"):
        novas.add("esquerda")
    if testar_tecla("right") or testar_tecla("d"):
        novas.add("direita")
    if testar_tecla("return") or testar_tecla("enter"):
        novas.add("enter")
    if testar_tecla("space"):
        novas.add("espaco")
    if testar_tecla("escape"):
        novas.add("escape")
    if testar_tecla("r"):
        novas.add("r")
    if testar_tecla("m"):
        novas.add("m")

    teclas_novas = novas - teclas_anteriores
    teclas_atuais = novas
    teclas_anteriores = set(novas)


def apertou(acao):
    return acao in teclas_novas


def segurando(acao):
    return acao in teclas_atuais


def nome_da_tecla(key):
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
    if texto == "r" or texto.endswith(".r"):
        return "r"
    if texto == "m" or texto.endswith(".m"):
        return "m"

    try:
        codigo = int(key)
    except Exception:
        codigo = None

    codigos = {
        273: "cima",
        274: "baixo",
        276: "esquerda",
        275: "direita",
        1073741906: "cima",
        1073741905: "baixo",
        1073741904: "esquerda",
        1073741903: "direita",
        32: "espaco",
        13: "enter",
        27: "escape",
    }

    if codigo in codigos:
        return codigos[codigo]

    return texto


def registrar_tecla_evento(tecla):
    global teclas_novas, teclas_atuais
    teclas_novas.add(tecla)
    teclas_atuais.add(tecla)


class CenaAbertura:
    def __init__(self):
        self.frame = 0
        self.duracao = 170

    def update(self):
        self.frame += 1

        if apertou("espaco") or apertou("enter"):
            return "menu"

        if self.frame >= self.duracao:
            return "menu"

        return None

    def draw(self):
        screen.fill((5, 10, 6))

        lua_y = 55
        if self.frame % 40 < 20:
            lua_y = 58

        soldado_x = -45 + self.frame * 2
        if soldado_x > 445:
            soldado_x = 445

        screen.draw.filled_circle((315, lua_y), 28, (210, 220, 180))
        preencher_retangulo(0, 285, 400, 115, (18, 38, 18))

        for i in range(9):
            x = i * 55 - (self.frame % 55)
            preencher_retangulo(x, 262, 20, 35, (20, 55, 20))
            screen.draw.filled_circle((x + 10, 258), 18, (35, 75, 30))

        desenhar_soldado_simples(soldado_x, 300, "direita", self.frame // 8)

        deslocamento = 0
        if self.frame % 30 < 15:
            deslocamento = 3

        screen.draw.text(
            "Operacao Labirinto",
            center=(200, 118 + deslocamento),
            fontsize=34,
            color=(240, 245, 225),
        )

        pontos = "." * ((self.frame // 20) % 4)

        screen.draw.text(
            "Carregando missao" + pontos,
            center=(200, 174),
            fontsize=24,
            color=(205, 230, 190),
        )

        screen.draw.text(
            "ESPACO pula abertura",
            center=(200, 365),
            fontsize=18,
            color=(160, 185, 150),
        )


class MenuPrincipal:
    def __init__(self):
        self.opcoes = [
            ("Iniciar jogo", "iniciar"),
            ("Sair", "sair"),
        ]
        self.indice = 0
        self.tempo = 0

    def update(self):
        self.tempo += 1

        if apertou("cima"):
            self.indice -= 1
            if self.indice < 0:
                self.indice = len(self.opcoes) - 1

        if apertou("baixo"):
            self.indice += 1
            if self.indice >= len(self.opcoes):
                self.indice = 0

        if apertou("enter") or apertou("espaco"):
            return self.opcoes[self.indice][1]

        return None

    def draw(self):
        screen.fill((15, 24, 16))

        brilho = 180
        if self.tempo % 60 < 30:
            brilho = 215

        screen.draw.text(
            "Labirinto militar",
            center=(200, 60),
            fontsize=40,
            color=(240, 245, 220),
        )

        screen.draw.text(
            "Projeto final kodland",
            center=(200, 103),
            fontsize=24,
            color=(brilho, 230, brilho),
        )

        screen.draw.text(
            "Autor: Arthur Bezerra Guimaraes",
            center=(200, 132),
            fontsize=18,
            color=(210, 220, 210),
        )

        screen.draw.line((60, 162), (340, 162), (110, 140, 100))

        y_inicial = 215

        for i, item in enumerate(self.opcoes):
            texto = item[0]

            if i == self.indice:
                cor = (255, 230, 120)
                prefixo = "> "
            else:
                cor = (220, 220, 220)
                prefixo = "  "

            screen.draw.text(
                prefixo + texto,
                center=(200, y_inicial + i * 45),
                fontsize=30,
                color=cor,
            )

        screen.draw.text(
            "Use setas ou W/S; ENTER ou ESPACO confirma",
            center=(200, 338),
            fontsize=17,
            color=(180, 210, 170),
        )

        screen.draw.text(
            "Objetivo: colete os kits e encontre o heliponto.",
            center=(200, 365),
            fontsize=17,
            color=(180, 200, 180),
        )

    def on_mouse_down(self, pos):
        y = pos[1]

        if y >= 195 and y <= 240:
            self.indice = 0
            return "iniciar"

        if y >= 240 and y <= 285:
            self.indice = 1
            return "sair"

        return None


class CenaFim:
    def __init__(self, pontos, total_kits):
        self.frame = 0
        self.pontos = pontos
        self.total_kits = total_kits

    def update(self):
        self.frame += 1

        if apertou("r"):
            return "reiniciar"

        if apertou("m") or apertou("escape"):
            return "menu"

        return None

    def draw(self):
        screen.fill((7, 14, 9))

        raio = 45
        if self.frame % 30 < 15:
            raio = 50

        screen.draw.filled_circle((200, 165), raio + 12, (40, 70, 35))
        screen.draw.filled_circle((200, 165), raio, (80, 120, 70))

        if self.frame % 20 < 10:
            preencher_retangulo(130, 162, 140, 6, (190, 210, 190))
        else:
            preencher_retangulo(197, 95, 6, 140, (190, 210, 190))

        brilho = 210
        if self.frame % 30 < 15:
            brilho = 250

        screen.draw.text(
            "MISSAO CUMPRIDA!",
            center=(200, 70),
            fontsize=36,
            color=(brilho, 255, brilho),
        )

        texto_pontos = "Suprimentos coletados: " + str(self.pontos) + "/" + str(self.total_kits)

        screen.draw.text(
            texto_pontos,
            center=(200, 245),
            fontsize=24,
            color="white",
        )

        screen.draw.text(
            "O soldado chegou ao heliponto.",
            center=(200, 282),
            fontsize=21,
            color=(220, 235, 210),
        )

        screen.draw.text(
            "R = jogar novamente",
            center=(200, 335),
            fontsize=22,
            color=(245, 230, 130),
        )

        screen.draw.text(
            "M = voltar ao menu",
            center=(200, 365),
            fontsize=22,
            color=(245, 230, 130),
        )


class Mapa:
    def dentro_do_mapa(self, grid_x, grid_y):
        return grid_x >= 0 and grid_x < COLUNAS and grid_y >= 0 and grid_y < LINHAS

    def centro_da_celula(self, grid_x, grid_y):
        return grid_x * TILE + TILE // 2, grid_y * TILE + TILE // 2

    def bloqueia(self, grid_x, grid_y):
        return not self.dentro_do_mapa(grid_x, grid_y)

    def draw(self):
        for linha in range(LINHAS):
            for coluna in range(COLUNAS):
                desenhar_tile_terra(coluna * TILE, linha * TILE)


class Objetos:
    def __init__(self):
        self.grade = [
            "..........",
            ".TTTTTTT..",
            "...K...T..",
            ".T.TTT.T..",
            ".T...T....",
            ".T.B.TTTT.",
            ".T.K...T..",
            ".TTTTT.T..",
            ".....B...H",
            "..S.......",
        ]

        self.bloqueadores = set(["T", "B", "S"])

    def objeto_em(self, grid_x, grid_y):
        if grid_x < 0 or grid_x >= COLUNAS or grid_y < 0 or grid_y >= LINHAS:
            return None

        return self.grade[grid_y][grid_x]

    def bloqueia(self, grid_x, grid_y):
        letra = self.objeto_em(grid_x, grid_y)
        return letra in self.bloqueadores

    def trocar(self, grid_x, grid_y, novo_valor):
        linha = list(self.grade[grid_y])
        linha[grid_x] = novo_valor
        self.grade[grid_y] = "".join(linha)

    def interagir(self, grid_x, grid_y):
        letra = self.objeto_em(grid_x, grid_y)

        if letra == "K":
            self.trocar(grid_x, grid_y, ".")
            return "kit"

        if letra == "H":
            return "heliponto"

        return None

    def contar_kits(self):
        total = 0

        for linha in self.grade:
            total += linha.count("K")

        return total

    def draw(self):
        for linha in range(LINHAS):
            for coluna in range(COLUNAS):
                letra = self.grade[linha][coluna]

                if letra != ".":
                    desenhar_objeto(letra, coluna * TILE, linha * TILE)


class PontoAnimavel:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.image = ""

    @property
    def pos(self):
        return self.x, self.y

    @pos.setter
    def pos(self, valor):
        self.x = valor[0]
        self.y = valor[1]


class Jogador:
    def __init__(self, mapa, objetos, callback_chegada):
        self.mapa = mapa
        self.objetos = objetos
        self.callback_chegada = callback_chegada

        self.grid_x = 0
        self.grid_y = 0
        self.direcao = "baixo"
        self.movendo = False
        self.frame = 0
        self.contador_frame = 0
        self.duracao_movimento = 0.08
        self.intervalo_frame = 3

        self.animacoes = {
            "baixo": ["soldado_baixo_0", "soldado_baixo_1"],
            "cima": ["soldado_cima_0", "soldado_cima_1"],
            "esquerda": ["soldado_esquerda_0", "soldado_esquerda_1"],
            "direita": ["soldado_direita_0", "soldado_direita_1"],
        }

        x, y = self.mapa.centro_da_celula(self.grid_x, self.grid_y)
        self.usar_actor = True

        try:
            self.actor = Actor(self.animacoes[self.direcao][0])
            self.actor.pos = (x, y)
        except Exception:
            self.usar_actor = False
            self.actor = PontoAnimavel(x, y)

    def definir_imagem(self, nome):
        if self.usar_actor:
            try:
                self.actor.image = nome
            except Exception:
                pass

    def draw(self):
        if self.usar_actor:
            try:
                self.actor.draw()
                return
            except Exception:
                pass

        desenhar_soldado_simples(self.actor.x, self.actor.y, self.direcao, self.frame)

    def update(self):
        self.atualizar_animacao()

        if self.movendo:
            return

        if segurando("cima"):
            self.tentar_mover(0, -1, "cima")
        elif segurando("baixo"):
            self.tentar_mover(0, 1, "baixo")
        elif segurando("esquerda"):
            self.tentar_mover(-1, 0, "esquerda")
        elif segurando("direita"):
            self.tentar_mover(1, 0, "direita")

    def atualizar_animacao(self):
        if not self.movendo:
            self.frame = 0
            self.definir_imagem(self.animacoes[self.direcao][0])
            return

        self.contador_frame += 1

        if self.contador_frame < self.intervalo_frame:
            return

        self.contador_frame = 0
        self.frame += 1

        if self.frame >= 2:
            self.frame = 0

        self.definir_imagem(self.animacoes[self.direcao][self.frame])

    def tentar_mover(self, dx, dy, direcao):
        self.direcao = direcao

        novo_x = self.grid_x + dx
        novo_y = self.grid_y + dy

        if self.mapa.bloqueia(novo_x, novo_y):
            return

        if self.objetos.bloqueia(novo_x, novo_y):
            return

        self.movendo = True
        self.frame = 0
        self.contador_frame = 0
        self.grid_x = novo_x
        self.grid_y = novo_y

        destino = self.mapa.centro_da_celula(self.grid_x, self.grid_y)

        try:
            animate(
                self.actor,
                tween="accel_decel",
                duration=self.duracao_movimento,
                pos=destino,
                on_finished=self.terminar_movimento,
            )
        except Exception:
            self.actor.pos = destino
            self.terminar_movimento()

    def terminar_movimento(self):
        self.movendo = False
        self.frame = 0
        self.contador_frame = 0
        self.definir_imagem(self.animacoes[self.direcao][0])
        self.callback_chegada(self.grid_x, self.grid_y)


class CicloJogo:
    def __init__(self):
        self.mapa = Mapa()
        self.objetos = Objetos()
        self.pontos = 0
        self.total_kits = self.objetos.contar_kits()
        self.mensagem = "Colete os kits e procure o heliponto."
        self.venceu = False
        self.jogador = Jogador(self.mapa, self.objetos, self.ao_chegar)

    def update(self):
        if apertou("escape"):
            return "menu"

        self.jogador.update()

        if self.venceu:
            return "fim"

        return None

    def draw(self):
        screen.fill((120, 92, 55))
        self.mapa.draw()
        self.objetos.draw()
        self.jogador.draw()
        self.desenhar_hud()

    def desenhar_hud(self):
        preencher_retangulo(0, 0, 400, 35, (0, 0, 0))

        screen.draw.text(
            "Kits: " + str(self.pontos) + "/" + str(self.total_kits),
            (8, 8),
            fontsize=21,
            color="white",
        )

        screen.draw.text(
            "ESC: menu",
            (292, 9),
            fontsize=17,
            color=(220, 220, 220),
        )

        preencher_retangulo(0, 366, 400, 34, (0, 0, 0))

        screen.draw.text(
            self.mensagem,
            center=(200, 383),
            fontsize=18,
            color=(245, 245, 185),
        )

    def ao_chegar(self, grid_x, grid_y):
        acao = self.objetos.interagir(grid_x, grid_y)

        if acao == "kit":
            self.pontos += 1
            self.mensagem = "Kit medico coletado."

        elif acao == "heliponto":
            if self.pontos >= self.total_kits:
                self.mensagem = "Missao cumprida."
                self.venceu = True
            else:
                faltam = self.total_kits - self.pontos
                self.mensagem = "Ainda faltam " + str(faltam) + " kit(s)."


estado = "abertura"
abertura = CenaAbertura()
menu = MenuPrincipal()
jogo = None
fim = None


def ir_para_menu():
    global estado, menu
    menu = MenuPrincipal()
    estado = "menu"


def iniciar_jogo():
    global estado, jogo
    jogo = CicloJogo()
    estado = "jogo"


def iniciar_fim(pontos, total_kits):
    global estado, fim
    fim = CenaFim(pontos, total_kits)
    estado = "fim"


def draw():
    if estado == "abertura":
        abertura.draw()

    elif estado == "menu":
        menu.draw()

    elif estado == "jogo":
        if jogo is None:
            screen.fill((120, 92, 55))
        else:
            jogo.draw()

    elif estado == "fim":
        fim.draw()


def update(dt=0):
    atualizar_teclado()

    if estado == "abertura":
        acao = abertura.update()

        if acao == "menu":
            ir_para_menu()

    elif estado == "menu":
        acao = menu.update()

        if acao == "iniciar":
            iniciar_jogo()
        elif acao == "sair":
            raise SystemExit

    elif estado == "jogo":
        acao = jogo.update()

        if acao == "menu":
            ir_para_menu()
        elif acao == "fim":
            iniciar_fim(jogo.pontos, jogo.total_kits)

    elif estado == "fim":
        acao = fim.update()

        if acao == "reiniciar":
            iniciar_jogo()
        elif acao == "menu":
            ir_para_menu()


def on_key_down(key):
    tecla = nome_da_tecla(key)
    registrar_tecla_evento(tecla)

    if estado == "abertura":
        if tecla == "espaco" or tecla == "enter":
            ir_para_menu()

    elif estado == "menu":
        acao = None

        if tecla == "cima":
            menu.indice -= 1
            if menu.indice < 0:
                menu.indice = len(menu.opcoes) - 1

        elif tecla == "baixo":
            menu.indice += 1
            if menu.indice >= len(menu.opcoes):
                menu.indice = 0

        elif tecla == "enter" or tecla == "espaco":
            acao = menu.opcoes[menu.indice][1]

        if acao == "iniciar":
            iniciar_jogo()
        elif acao == "sair":
            raise SystemExit

    elif estado == "jogo":
        if tecla == "escape":
            ir_para_menu()

    elif estado == "fim":
        if tecla == "r":
            iniciar_jogo()
        elif tecla == "m" or tecla == "escape":
            ir_para_menu()


def on_mouse_down(pos, button=None):
    if estado == "menu":
        acao = menu.on_mouse_down(pos)

        if acao == "iniciar":
            iniciar_jogo()
        elif acao == "sair":
            raise SystemExit
