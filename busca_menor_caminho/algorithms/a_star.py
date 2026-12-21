"""Busca A* com movimentos ortogonais e diagonais opcionais."""

from collections.abc import Iterable
from heapq import heappop, heappush
from itertools import count
from math import inf

from .common import (
    DIAGONAL_COST,
    Position,
    SearchResult,
    get_neighbors,
    reconstruct_path,
    validate_inputs,
)


def a_star(
    start_pos: Position,
    goal_pos: Position,
    obstacles: Iterable[Position],
    max_y: int,
    max_x: int,
    *,
    allow_diagonal: bool = True,
) -> SearchResult:
    """Encontra um caminho de menor custo usando A*.

    Movimentos ortogonais custam 1; diagonais custam 1,4. A heurística é
    octil com diagonais e Manhattan sem diagonais. Uma diagonal pode
    passar entre obstáculos adjacentes, preservando a regra original.

    Retorna ``(caminho, expandidos)``. O caminho inclui início e destino;
    é vazio quando não existe solução. Se os extremos forem iguais,
    contém somente essa posição. ``expandidos`` reúne as posições cujos
    vizinhos foram examinados, portanto não inclui o destino.

    As coordenadas são tuplas ``(linha, coluna)``. Entradas inválidas,
    inclusive extremos bloqueados, geram ``ValueError``.
    """
    blocked = validate_inputs(start_pos, goal_pos, obstacles, max_y, max_x)
    if not isinstance(allow_diagonal, bool):
        raise ValueError("allow_diagonal deve ser True ou False.")

    def heuristic(position: Position) -> float:
        dy = abs(position[0] - goal_pos[0])
        dx = abs(position[1] - goal_pos[1])
        if not allow_diagonal:
            return float(dy + dx)
        diagonals = min(dy, dx)
        straights = max(dy, dx) - diagonals
        return DIAGONAL_COST * diagonals + straights

    sequence = count()
    frontier: list[tuple[float, int, float, Position]] = [
        (heuristic(start_pos), next(sequence), 0.0, start_pos)
    ]
    costs = {start_pos: 0.0}
    parents: dict[Position, Position | None] = {start_pos: None}
    visited: set[Position] = set()

    while frontier:
        _, _, current_cost, position = heappop(frontier)
        # Um caminho melhor pode ter deixado uma entrada antiga na fila.
        if current_cost > costs[position]:
            continue
        if position == goal_pos:
            return reconstruct_path(parents, goal_pos), visited

        visited.add(position)
        for neighbor, move_cost in get_neighbors(
            position, blocked, max_y, max_x, allow_diagonal=allow_diagonal
        ):
            new_cost = current_cost + move_cost
            if new_cost < costs.get(neighbor, inf):
                costs[neighbor] = new_cost
                parents[neighbor] = position
                heappush(
                    frontier,
                    (
                        new_cost + heuristic(neighbor),
                        next(sequence),
                        new_cost,
                        neighbor,
                    ),
                )

    return [], visited
