"""
cenas.py
--------
Cenas animadas fora da fase principal:
- abertura antes do menu;
- encerramento ao terminar o jogo.
"""

import math

from pgzero.rect import Rect


class CenaAbertura:
    def __init__(self):
        self.frame = 0
        self.duracao = 190

    def update(self):
        self.frame += 1

        if self.frame >= self.duracao:
            return "terminou"

        return None

    def draw(self, screen):
        screen.fill((5, 10, 6))

        lua_y = 55 + int(math.sin(self.frame / 20) * 4)
        soldado_x = -45 + self.frame * 2
        if soldado_x > 445:
            soldado_x = 445

        screen.draw.filled_circle((315, lua_y), 28, (210, 220, 180))
        screen.draw.filled_rect(Rect(0, 285, 400, 115), (18, 38, 18))

        for i in range(9):
            x = i * 55 - (self.frame % 55)
            screen.draw.filled_rect(Rect(x, 262, 20, 35), (20, 55, 20))
            screen.draw.filled_circle((x + 10, 258), 18, (35, 75, 30))

        screen.draw.filled_circle((soldado_x, 270), 12, (90, 110, 45))
        screen.draw.filled_rect(Rect(soldado_x - 8, 282, 16, 28), (70, 95, 45))
        screen.draw.filled_rect(Rect(soldado_x - 13, 310, 10, 22), (55, 70, 40))
        screen.draw.filled_rect(Rect(soldado_x + 3, 310, 10, 22), (55, 70, 40))

        deslocamento = math.sin(self.frame / 9) * 5

        screen.draw.text(
            "Operação Labirinto",
            center=(200, 118 + deslocamento),
            fontsize=36,
            color=(240, 245, 225),
            shadow=(2, 2),
        )

        pontos = "." * ((self.frame // 20) % 4)

        screen.draw.text(
            "Carregando missão" + pontos,
            center=(200, 174),
            fontsize=24,
            color=(205, 230, 190),
        )

        screen.draw.text(
            "Aperte ESPAÇO para pular",
            center=(200, 365),
            fontsize=18,
            color=(160, 185, 150),
        )

    def on_key_down(self, tecla):
        if tecla == "espaco" or tecla == "enter":
            return "pular"

        return None


class CenaFim:
    def __init__(self, pontos, total_itens):
        self.frame = 0
        self.pontos = pontos
        self.total_itens = total_itens

    def update(self):
        self.frame += 1

    def draw(self, screen):
        screen.fill((7, 14, 9))

        centro_x = 200
        centro_y = 165

        raio = 35 + int(math.sin(self.frame / 8) * 4)
        screen.draw.filled_circle((centro_x, centro_y), raio + 12, (40, 70, 35))
        screen.draw.filled_circle((centro_x, centro_y), raio, (80, 120, 70))

        helice = self.frame % 360
        tamanho = 70

        x1 = centro_x - tamanho
        x2 = centro_x + tamanho
        y1 = centro_y - 4
        y2 = centro_y + 4

        if helice % 20 < 10:
            screen.draw.filled_rect(Rect(x1, centro_y - 3, tamanho * 2, 6), (190, 210, 190))
        else:
            screen.draw.filled_rect(Rect(centro_x - 3, centro_y - tamanho, 6, tamanho * 2), (190, 210, 190))

        brilho = 185 + int(math.sin(self.frame / 7) * 45)

        screen.draw.text(
            "MISSÃO CUMPRIDA!",
            center=(200, 70),
            fontsize=37,
            color=(brilho, 255, brilho),
            shadow=(2, 2),
        )

        texto_pontos = "Suprimentos coletados: " + str(self.pontos) + "/" + str(self.total_itens)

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

    def on_key_down(self, tecla):
        if tecla == "r":
            return "reiniciar"

        if tecla == "m":
            return "menu"

        return None


class CenaFimSalvamento:
    def __init__(self, kits_usados):
        self.frame = 0
        self.kits_usados = kits_usados

    def update(self):
        self.frame += 1

    def draw(self, screen):
        screen.fill((8, 20, 13))

        brilho = 185 + int(math.sin(self.frame / 7) * 45)
        pulso = int(math.sin(self.frame / 10) * 4)

        screen.draw.filled_rect(Rect(0, 285, 400, 115), (20, 45, 25))
        screen.draw.filled_circle((200, 185), 72 + pulso, (38, 78, 48))
        screen.draw.filled_circle((200, 185), 54 + pulso, (70, 125, 80))

        # Soldado em recuperação no centro da cena.
        screen.draw.filled_circle((176, 175), 13, (90, 110, 45))
        screen.draw.filled_rect(Rect(188, 169, 42, 14), (70, 95, 45))
        screen.draw.filled_rect(Rect(225, 166, 12, 8), (55, 70, 40))
        screen.draw.filled_rect(Rect(225, 180, 12, 8), (55, 70, 40))

        screen.draw.filled_rect(Rect(160, 210, 80, 30), (225, 230, 210))
        screen.draw.filled_rect(Rect(190, 214, 20, 22), (180, 40, 40))
        screen.draw.filled_rect(Rect(181, 223, 38, 6), (180, 40, 40))

        screen.draw.text(
            "MISSÃO CUMPRIDA!",
            center=(200, 62),
            fontsize=36,
            color=(brilho, 255, brilho),
            shadow=(2, 2),
        )

        screen.draw.text(
            "O soldado ferido foi salvo.",
            center=(200, 258),
            fontsize=23,
            color=(230, 245, 220),
        )

        texto_kits = "Kits médicos aplicados: " + str(self.kits_usados) + "/" + str(self.kits_usados)

        screen.draw.text(
            texto_kits,
            center=(200, 292),
            fontsize=21,
            color="white",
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

    def on_key_down(self, tecla):
        if tecla == "r":
            return "reiniciar"

        if tecla == "m":
            return "menu"

        return None
