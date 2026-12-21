"""Execute da raiz do projeto com: python -m examples.terminal."""

from busca_menor_caminho import a_star, bfs
from busca_menor_caminho.algorithms.common import DIAGONAL_COST


def main() -> None:
    """Compara os algoritmos em uma grade 5 x 5 com obstáculos."""
    start = (0, 0)
    goal = (4, 4)
    obstacles = {(1, 1), (1, 2), (2, 2), (3, 2)}
    searches = (
        ("BFS (4 direções)", bfs, {}),
        ("A* (4 direções)", a_star, {"allow_diagonal": False}),
        ("A* (com diagonais)", a_star, {"allow_diagonal": True}),
    )
    for name, algorithm, options in searches:
        path, visited = algorithm(start, goal, obstacles, 5, 5, **options)
        print(name)
        if path:
            cost = sum(
                DIAGONAL_COST if y1 != y2 and x1 != x2 else 1.0
                for (y1, x1), (y2, x2) in zip(path, path[1:])
            )
            print(f"  Caminho: {path}")
            print(f"  Passos: {len(path) - 1} | Custo: {cost:.1f}")
        else:
            print("  Nenhum caminho encontrado.")
        print(f"  Posições expandidas: {len(visited)}\n")


if __name__ == "__main__":
    main()

