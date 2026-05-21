"""
objetos.py
----------
Objetos desenhados sobre o mapa.

Alguns bloqueiam passagem, outros são coletáveis ou especiais.
"""

from mapa import COLUNAS, LINHAS, TILE


class Objetos:
    GRADE_FASE_1 = [
        "..........",
        ".TTTTTTT..",
        "...K...T..",
        ".T.TTT.T..",
        ".T...T....",
        ".T.C.TTTT.",
        ".T.K...R..",
        ".TTTTT.T..",
        ".....B...H",
        "..S.......",
    ]

    GRADE_FASE_2 = [
        "..........",
        ".TTTTTTT..",
        ".T.....T..",
        ".T.TTT.T..",
        ".T...W.T..",
        ".TTTTT.T..",
        ".T.......T",
        "..TT..TT..",
        "...T..T...",
        "..........",
    ]

    def __init__(self, fase=1):
        # . = vazio
        # T = árvore
        # R = pedra
        # C = caixa
        # B = barril
        # F = cerca
        # K = kit médico coletável
        # H = heliponto / saída
        # O = cone
        # S = placa stop
        # W = soldado ferido
        # Todos os kits e o heliponto são alcançáveis a partir do início.
        if fase == 2:
            self.grade = list(self.GRADE_FASE_2)
        else:
            self.grade = list(self.GRADE_FASE_1)

        self.imagens = {
            "T": "obj_arvore",
            "R": "obj_pedra",
            "C": "obj_caixa",
            "B": "obj_barril",
            "F": "obj_cerca",
            "K": "obj_medkit",
            "H": "obj_heliponto",
            "O": "obj_cone",
            "S": "obj_stop",
            "W": "soldado_baixo_0",
        }

        self.objetos_bloqueados = {"T", "R", "C", "B", "F", "O", "S"}

    def draw(self, screen, visivel=None):
        for linha in range(LINHAS):
            for coluna in range(COLUNAS):
                if visivel is not None and not visivel(coluna, linha):
                    continue

                letra = self.grade[linha][coluna]

                if letra == ".":
                    continue

                imagem = self.imagens[letra]
                x = coluna * TILE
                y = linha * TILE

                screen.blit(imagem, (x, y))

    def objeto_em(self, grid_x, grid_y):
        if grid_x < 0 or grid_x >= COLUNAS or grid_y < 0 or grid_y >= LINHAS:
            return None

        return self.grade[grid_y][grid_x]

    def objeto_bloqueia(self, grid_x, grid_y):
        letra = self.objeto_em(grid_x, grid_y)
        return letra in self.objetos_bloqueados

    def trocar_objeto(self, grid_x, grid_y, novo_valor):
        linha = list(self.grade[grid_y])
        linha[grid_x] = novo_valor
        self.grade[grid_y] = "".join(linha)

    def interagir(self, grid_x, grid_y):
        letra = self.objeto_em(grid_x, grid_y)

        if letra == "K":
            self.trocar_objeto(grid_x, grid_y, ".")
            return "coletou_kit"

        if letra == "H":
            return "chegou_heliponto"

        if letra == "W":
            return "encontrou_soldado"

        return None

    def contar_itens(self):
        total = 0

        for linha in self.grade:
            total += linha.count("K")

        return total
