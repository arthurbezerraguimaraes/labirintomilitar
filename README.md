# Labirinto militar em PgZero

Projeto didático dividido em arquivos:

- `main.py`: entrada do PgZero e controle das telas.
- `menu.py`: menu inicial com título, subtítulo e autor.
- `cenas.py`: abertura animada e cena final animada.
- `ciclo.py`: ciclo principal da fase, HUD e visão limitada.
- `jogador.py`: jogador, sprites e movimento com `animate()`.
- `mapa.py`: terreno caminhável sempre com `tile_grama`.
- `objetos.py`: objetos, bloqueios, itens e heliponto.

## Como rodar

```bash
pip install pgzero pygame
pgzrun main.py
```

## Música

A música `militar.mp3` fica na pasta `music/` e toca em looping durante o jogo.

## Observação

O PgZero cria automaticamente alguns nomes durante a execução, como `screen`, `keyboard`, `Actor`, `animate` e `music`.

Por isso, esta versão não usa:

```python
from pgzero.builtins import ...
```
