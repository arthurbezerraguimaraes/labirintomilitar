"""
jogador.py
----------
Tudo que pertence ao jogador:
- posição na grade;
- Actor do soldado;
- animação de sprites;
- movimento suave usando animate().
"""

from mapa import TILE


class Jogador:
    def __init__(
        self,
        grid_x,
        grid_y,
        mapa,
        actor_cls,
        animate_func,
        ao_chegar_na_casa=None,
    ):
        self.grid_x = grid_x
        self.grid_y = grid_y
        self.mapa = mapa
        self.Actor = actor_cls
        self.animate = animate_func
        self.ao_chegar_na_casa = ao_chegar_na_casa

        self.direcao = "baixo"
        self.frame = 0
        self.contador_frame = 0
        self.movendo = False

        # Menor = troca de sprite mais rápida.
        self.velocidade_animacao = 2

        # Menor = deslocamento mais rápido entre células.
        self.duracao_movimento = 0.11

        self.animacoes = {
            "baixo": [
                "soldado_baixo_0",
                "soldado_baixo_1",
                "soldado_baixo_2",
                "soldado_baixo_3",
            ],
            "cima": [
                "soldado_cima_0",
                "soldado_cima_1",
                "soldado_cima_2",
                "soldado_cima_3",
            ],
            "esquerda": [
                "soldado_esquerda_0",
                "soldado_esquerda_1",
                "soldado_esquerda_2",
                "soldado_esquerda_3",
            ],
            "direita": [
                "soldado_direita_0",
                "soldado_direita_1",
                "soldado_direita_2",
                "soldado_direita_3",
            ],
        }

        self.actor = self.Actor(self.animacoes[self.direcao][0])
        self.actor.pos = self.mapa.centro_da_celula(self.grid_x, self.grid_y)

    def draw(self):
        self.actor.draw()

    def update(self, objetos, teclado):
        self.atualizar_sprite_animado()

        if self.movendo:
            return

        if teclado.up:
            self.tentar_mover(0, -1, "cima", objetos)

        elif teclado.down:
            self.tentar_mover(0, 1, "baixo", objetos)

        elif teclado.left:
            self.tentar_mover(-1, 0, "esquerda", objetos)

        elif teclado.right:
            self.tentar_mover(1, 0, "direita", objetos)

    def atualizar_sprite_animado(self):
        if not self.movendo:
            self.actor.image = self.animacoes[self.direcao][0]
            return

        self.contador_frame += 1

        if self.contador_frame < self.velocidade_animacao:
            return

        self.contador_frame = 0
        self.frame += 1

        if self.frame >= len(self.animacoes[self.direcao]):
            self.frame = 0

        self.actor.image = self.animacoes[self.direcao][self.frame]

    def tentar_mover(self, dx, dy, direcao, objetos):
        if self.movendo:
            return

        self.direcao = direcao
        self.actor.image = self.animacoes[self.direcao][0]

        novo_x = self.grid_x + dx
        novo_y = self.grid_y + dy

        if self.mapa.terreno_bloqueia(novo_x, novo_y):
            return

        if objetos.objeto_bloqueia(novo_x, novo_y):
            return

        self.movendo = True
        self.frame = 0
        self.contador_frame = 0

        self.grid_x = novo_x
        self.grid_y = novo_y

        destino = self.mapa.centro_da_celula(self.grid_x, self.grid_y)

        self.animate(
            self.actor,
            tween="accel_decel",
            duration=self.duracao_movimento,
            pos=destino,
            on_finished=self.terminar_movimento,
        )

    def terminar_movimento(self):
        self.movendo = False
        self.frame = 0
        self.contador_frame = 0
        self.actor.image = self.animacoes[self.direcao][0]

        if self.ao_chegar_na_casa is not None:
            self.ao_chegar_na_casa(self.grid_x, self.grid_y)
