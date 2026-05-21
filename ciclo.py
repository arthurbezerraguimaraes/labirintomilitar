"""
ciclo.py
--------
Parte cíclica do jogo: aquilo que acontece durante a fase.

Aqui ficam:
- criação do mapa;
- criação dos objetos;
- criação do jogador;
- pontuação;
- regra de vitória;
- visão limitada ao redor do jogador.
"""

from pgzero.rect import Rect

from jogador import Jogador
from mapa import Mapa
from objetos import Objetos


class CicloJogo:
    def __init__(self, actor_cls, animate_func, fase=1, kits_iniciais=0):
        self.fase = fase
        self.mapa = Mapa()
        self.objetos = Objetos(fase=fase)

        if self.fase == 2:
            self.pontos = kits_iniciais
            self.total_itens = kits_iniciais
            self.mensagem = "Encontre o soldado ferido."
        else:
            self.pontos = 0
            self.total_itens = self.objetos.contar_itens()
            self.mensagem = "Colete os kits e vá até o heliponto."

        self.frame_mensagem = 0
        self.venceu = False
        self.fase1_completa = False

        # A visão é circular em volta da posição do jogador.
        self.raio_visao = 3.15

        self.jogador = Jogador(
            grid_x=0,
            grid_y=0,
            mapa=self.mapa,
            actor_cls=actor_cls,
            animate_func=animate_func,
            ao_chegar_na_casa=self.ao_chegar_na_casa,
        )

    def update(self, teclado):
        self.frame_mensagem += 1

        if self.fase1_completa:
            return "fase1_completa"

        if self.venceu:
            return "venceu"

        self.jogador.update(self.objetos, teclado)

        if self.fase1_completa:
            return "fase1_completa"

        if self.venceu:
            return "venceu"

        return None

    def casa_visivel(self, coluna, linha):
        dx = coluna - self.jogador.grid_x
        dy = linha - self.jogador.grid_y
        distancia_quadrada = dx * dx + dy * dy
        raio_quadrado = self.raio_visao * self.raio_visao

        return distancia_quadrada <= raio_quadrado

    def draw(self, screen):
        screen.fill((0, 0, 0))

        self.mapa.draw(screen, self.casa_visivel)
        self.objetos.draw(screen, self.casa_visivel)
        self.jogador.draw()
        self.desenhar_sombra_da_visao(screen)
        self.desenhar_hud(screen)

    def desenhar_sombra_da_visao(self, screen):
        # Reforça a sensação de escuridão fora do campo de visão.
        # As casas invisíveis já ficam pretas porque a tela foi preenchida com preto.
        # Aqui desenhamos uma borda escura suave em volta da visão.
        x = self.jogador.actor.x
        y = self.jogador.actor.y

        screen.draw.circle((x, y), 128, (40, 55, 40))
        screen.draw.circle((x, y), 129, (20, 30, 20))

    def desenhar_hud(self, screen):
        screen.draw.filled_rect(
            Rect(0, 0, 400, 34),
            (0, 0, 0),
        )

        if self.fase == 2:
            texto_kits = "Kits prontos: " + str(self.pontos) + "/" + str(self.total_itens)
        else:
            texto_kits = "Kits: " + str(self.pontos) + "/" + str(self.total_itens)

        screen.draw.text(
            texto_kits,
            (8, 7),
            fontsize=22,
            color="white",
        )

        screen.draw.text(
            "ESC: menu",
            (290, 7),
            fontsize=18,
            color=(220, 220, 220),
        )

        screen.draw.filled_rect(
            Rect(0, 366, 400, 34),
            (0, 0, 0),
        )

        screen.draw.text(
            self.mensagem,
            center=(200, 383),
            fontsize=18,
            color=(240, 240, 180),
        )

    def ao_chegar_na_casa(self, grid_x, grid_y):
        acao = self.objetos.interagir(grid_x, grid_y)

        if acao == "coletou_kit":
            self.pontos += 1
            self.mensagem = "Kit médico coletado!"
            self.frame_mensagem = 0

        elif acao == "chegou_heliponto":
            if self.pontos >= self.total_itens:
                self.mensagem = "Heliponto alcançado. Procure o soldado ferido!"
                self.fase1_completa = True
            else:
                self.mensagem = "Ainda faltam kits antes de terminar a missão."
                self.frame_mensagem = 0

        elif acao == "encontrou_soldado":
            if self.pontos >= self.total_itens:
                self.objetos.trocar_objeto(grid_x, grid_y, ".")
                self.pontos = 0
                self.mensagem = "Kit médico aplicado. Soldado salvo!"
                self.venceu = True
            else:
                self.mensagem = "Você precisa de todos os kits médicos."
                self.frame_mensagem = 0

    def on_key_down(self, tecla):
        if tecla == "escape":
            return "menu"

        return None
