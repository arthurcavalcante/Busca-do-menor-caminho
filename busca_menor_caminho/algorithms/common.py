"""Tipos e operações compartilhados pelos algoritmos de busca."""

from collections.abc import Iterable, Iterator, Mapping
from typing import TypeAlias

Position: TypeAlias = tuple[int, int]
SearchResult: TypeAlias = tuple[list[Position], set[Position]]

ORTHOGONAL_COST = 1.0
DIAGONAL_COST = 1.4

MOVES_BFS: tuple[Position, ...] = ((1, 0), (-1, 0), (0, 1), (0, -1))
ORTHOGONAL_MOVES = tuple((move, ORTHOGONAL_COST) for move in MOVES_BFS)
DIAGONAL_MOVES = tuple(
    (move, DIAGONAL_COST) for move in ((1, 1), (-1, 1), (1, -1), (-1, -1))
)
MOVES = ORTHOGONAL_MOVES + DIAGONAL_MOVES


def validate_dimensions(max_y: int, max_x: int) -> None:
    """Rejeita dimensões que não sejam inteiros positivos."""
    for name, value in (("max_y", max_y), ("max_x", max_x)):
        if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
            raise ValueError(f"{name} deve ser um inteiro positivo.")


def _validate_position(
    position: Position, name: str, max_y: int, max_x: int
) -> None:
    if (
        not isinstance(position, tuple)
        or len(position) != 2
        or any(
            isinstance(value, bool) or not isinstance(value, int)
            for value in position
        )
    ):
        raise ValueError(f"{name} deve ser uma tupla (linha, coluna) de inteiros.")
    y, x = position
    if not (0 <= y < max_y and 0 <= x < max_x):
        raise ValueError(f"{name} está fora dos limites da grade: {position}.")


def validate_inputs(
    start_pos: Position,
    goal_pos: Position,
    obstacles: Iterable[Position],
    max_y: int,
    max_x: int,
) -> set[Position]:
    """Valida a grade e devolve uma cópia dos obstáculos como conjunto.

    As coordenadas são tuplas de inteiros, na ordem ``(linha, coluna)``,
    com índices começando em zero. Início e destino devem estar livres.
    """
    validate_dimensions(max_y, max_x)
    _validate_position(start_pos, "start_pos", max_y, max_x)
    _validate_position(goal_pos, "goal_pos", max_y, max_x)

    try:
        iterator = iter(obstacles)
    except TypeError as error:
        raise ValueError("obstacles deve ser um iterável de posições.") from error

    blocked: set[Position] = set()
    for obstacle in iterator:
        _validate_position(obstacle, "Obstáculo", max_y, max_x)
        blocked.add(obstacle)

    if start_pos in blocked:
        raise ValueError("A posição inicial não pode ser um obstáculo.")
    if goal_pos in blocked:
        raise ValueError("A posição de destino não pode ser um obstáculo.")
    return blocked


def get_neighbors(
    position: Position,
    obstacles: set[Position],
    max_y: int,
    max_x: int,
    *,
    allow_diagonal: bool = False,
) -> Iterator[tuple[Position, float]]:
    """Produz posições livres adjacentes e os custos dos movimentos.

    Como no código original, uma diagonal é permitida mesmo que as células
    ortogonais ao lado estejam bloqueadas: somente o destino é verificado.
    """
    y, x = position
    moves = MOVES if allow_diagonal else ORTHOGONAL_MOVES
    for (dy, dx), cost in moves:
        neighbor = y + dy, x + dx
        next_y, next_x = neighbor
        if (
            0 <= next_y < max_y
            and 0 <= next_x < max_x
            and neighbor not in obstacles
        ):
            yield neighbor, cost


def reconstruct_path(
    parents: Mapping[Position, Position | None], goal_pos: Position
) -> list[Position]:
    """Reconstrói o caminho completo, incluindo início e destino."""
    path: list[Position] = []
    position: Position | None = goal_pos
    while position is not None:
        path.append(position)
        position = parents[position]
    path.reverse()
    return path
