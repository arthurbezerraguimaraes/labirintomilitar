"""
mapa.py
-------
Mapa do terreno.

Nesta versão, todos os caminhos caminháveis usam o mesmo tile: tile_grama.
As paredes e bloqueios são criados pelos objetos em objetos.py.
"""

TILE = 40
COLUNAS = 10
LINHAS = 10


class Mapa:
    def __init__(self):
        self.tile_caminhavel = "tile_grama"

    def draw(self, screen, visivel=None):
        for linha in range(LINHAS):
            for coluna in range(COLUNAS):
                if visivel is not None and not visivel(coluna, linha):
                    continue

                x = coluna * TILE
                y = linha * TILE

                screen.blit(self.tile_caminhavel, (x, y))

    def dentro_do_mapa(self, grid_x, grid_y):
        return (
            grid_x >= 0
            and grid_x < COLUNAS
            and grid_y >= 0
            and grid_y < LINHAS
        )

    def terreno_bloqueia(self, grid_x, grid_y):
        if not self.dentro_do_mapa(grid_x, grid_y):
            return True

        return False

    def centro_da_celula(self, grid_x, grid_y):
        x = grid_x * TILE + TILE // 2
        y = grid_y * TILE + TILE // 2
        return x, y
