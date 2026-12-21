"""Busca em largura para uma grade com quatro direções e custo uniforme."""

from collections import deque
from collections.abc import Iterable

from .common import (
    Position,
    SearchResult,
    get_neighbors,
    reconstruct_path,
    validate_inputs,
)


def bfs(
    start_pos: Position,
    goal_pos: Position,
    obstacles: Iterable[Position],
    max_y: int,
    max_x: int,
) -> SearchResult:
    """Encontra um caminho com o menor número de movimentos ortogonais.

    Retorna ``(caminho, expandidos)``. O caminho inclui início e destino;
    é vazio quando não existe solução. Se os extremos forem iguais,
    contém somente essa posição. ``expandidos`` reúne as posições cujos
    vizinhos foram examinados, portanto não inclui o destino.

    As coordenadas são tuplas ``(linha, coluna)``. Entradas inválidas,
    inclusive extremos bloqueados, geram ``ValueError``.
    """
    blocked = validate_inputs(start_pos, goal_pos, obstacles, max_y, max_x)
    frontier = deque([start_pos])
    parents: dict[Position, Position | None] = {start_pos: None}
    visited: set[Position] = set()

    while frontier:
        position = frontier.popleft()
        if position == goal_pos:
            return reconstruct_path(parents, goal_pos), visited

        visited.add(position)
        for neighbor, _ in get_neighbors(position, blocked, max_y, max_x):
            # O registro do pai também marca a descoberta ao entrar na fila.
            if neighbor not in parents:
                parents[neighbor] = position
                frontier.append(neighbor)

    return [], visited


# Mantém o nome usado no código original.
BFS = bfs
