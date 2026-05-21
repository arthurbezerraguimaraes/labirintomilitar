"""
menu.py
-------
Menu principal antes do jogo começar.
"""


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

    def draw(self, screen):
        screen.fill((15, 24, 16))

        brilho = 150 + int((self.tempo % 60) * 1.2)
        if brilho > 220:
            brilho = 220

        screen.draw.text(
            "Labirinto militar",
            center=(200, 60),
            fontsize=40,
            color=(240, 245, 220),
            shadow=(2, 2),
        )

        screen.draw.text(
            "Projeto final kodland",
            center=(200, 103),
            fontsize=24,
            color=(brilho, 230, brilho),
        )

        screen.draw.text(
            "Autor: Arthur Bezerra Guimarães",
            center=(200, 132),
            fontsize=18,
            color=(210, 220, 210),
        )

        screen.draw.line((60, 162), (340, 162), (110, 140, 100))

        y_inicial = 215

        for i, item in enumerate(self.opcoes):
            texto = item[0]
            selecionado = i == self.indice

            if selecionado:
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
            "Use as setas e ENTER",
            center=(200, 338),
            fontsize=18,
            color=(180, 210, 170),
        )

        screen.draw.text(
            "Objetivo: colete kits, vá ao heliponto e salve o soldado.",
            center=(200, 365),
            fontsize=17,
            color=(180, 200, 180),
        )

    def on_key_down(self, tecla):
        if tecla == "cima":
            self.indice -= 1
            if self.indice < 0:
                self.indice = len(self.opcoes) - 1

        elif tecla == "baixo":
            self.indice += 1
            if self.indice >= len(self.opcoes):
                self.indice = 0

        elif tecla == "enter" or tecla == "espaco":
            item = self.opcoes[self.indice]
            return item[1]

        return None
