"""Testes de contrato e de custo ótimo, sem dependências de Jupyter."""

import random
import unittest
from itertools import product

from busca_menor_caminho import BFS, a_star, bfs


def reference_cost(start, goal, obstacles, rows, cols, *, diagonal):
    """Dijkstra simples e independente; custos inteiros evitam arredondamento.

    A seleção linear do menor custo e a enumeração de todas as células tornam
    esta referência adequada apenas às pequenas grades usadas nos testes.
    """
    pending = {
        (row, col)
        for row in range(rows)
        for col in range(cols)
        if (row, col) not in obstacles
    }
    distances = {start: 0}
    while pending:
        current = min(pending, key=lambda cell: distances.get(cell, float("inf")))
        if current not in distances:
            return None
        if current == goal:
            return distances[current]
        pending.remove(current)
        for neighbor in pending:
            dy = abs(neighbor[0] - current[0])
            dx = abs(neighbor[1] - current[1])
            if dy + dx == 1:
                step_cost = 10
            elif diagonal and dy == dx == 1:
                step_cost = 14
            else:
                continue
            candidate = distances[current] + step_cost
            if candidate < distances.get(neighbor, float("inf")):
                distances[neighbor] = candidate
    return None


class AlgorithmTests(unittest.TestCase):
    """Verifica as regras públicas e regressões da busca de menor caminho."""

    def assert_valid_path(self, path, start, goal, obstacles, rows, cols, *, diagonal):
        self.assertIsInstance(path, list)
        self.assertTrue(path)
        self.assertEqual(path[0], start)
        self.assertEqual(path[-1], goal)
        self.assertEqual(len(path), len(set(path)), "O caminho não deve conter ciclos.")
        for row, col in path:
            self.assertGreaterEqual(row, 0)
            self.assertLess(row, rows)
            self.assertGreaterEqual(col, 0)
            self.assertLess(col, cols)
            self.assertNotIn((row, col), obstacles)
        cost = 0
        for previous, current in zip(path, path[1:]):
            dy = abs(current[0] - previous[0])
            dx = abs(current[1] - previous[1])
            self.assertEqual(max(dy, dx) if diagonal else dy + dx, 1)
            cost += 14 if dy == dx == 1 else 10
        return cost

    def test_bfs_alias_preserves_public_name(self):
        self.assertIs(BFS, bfs)

    def test_bfs_finds_shortest_four_direction_path(self):
        path, visited = bfs((0, 0), (3, 4), set(), 4, 5)
        cost = self.assert_valid_path(path, (0, 0), (3, 4), set(), 4, 5, diagonal=False)
        self.assertEqual(cost, 70)
        self.assertIn((0, 0), visited)
        self.assertNotIn((3, 4), visited)

    def test_a_star_uses_diagonal_cost(self):
        path, _ = a_star((0, 0), (3, 4), set(), 4, 5)
        cost = self.assert_valid_path(path, (0, 0), (3, 4), set(), 4, 5, diagonal=True)
        self.assertEqual(cost, 52)

    def test_a_star_can_disable_diagonals(self):
        path, _ = a_star((0, 0), (3, 4), set(), 4, 5, allow_diagonal=False)
        cost = self.assert_valid_path(path, (0, 0), (3, 4), set(), 4, 5, diagonal=False)
        self.assertEqual(cost, 70)

    def test_diagonals_preserve_original_corner_cutting_rule(self):
        obstacles = {(0, 1), (1, 0)}
        path, _ = a_star((0, 0), (1, 1), obstacles, 2, 2)
        self.assertEqual(path, [(0, 0), (1, 1)])
        self.assertEqual(bfs((0, 0), (1, 1), obstacles, 2, 2)[0], [])
        self.assertEqual(
            a_star((0, 0), (1, 1), obstacles, 2, 2, allow_diagonal=False)[0], []
        )

    def test_rectangle_uses_rows_and_columns_in_correct_order(self):
        obstacles = {(0, 2), (1, 4)}
        for solver, diagonal in ((bfs, False), (a_star, True)):
            with self.subTest(solver=solver.__name__):
                path, _ = solver((1, 0), (0, 5), obstacles, 2, 6)
                cost = self.assert_valid_path(
                    path, (1, 0), (0, 5), obstacles, 2, 6, diagonal=diagonal
                )
                self.assertEqual(
                    cost, reference_cost((1, 0), (0, 5), obstacles, 2, 6, diagonal=diagonal)
                )

    def test_blocked_route_returns_empty_path_and_reachable_cells(self):
        obstacles = {(1, 0), (1, 1), (1, 2)}
        for solver in (bfs, a_star):
            with self.subTest(solver=solver.__name__):
                path, visited = solver((0, 0), (2, 2), obstacles, 3, 3)
                self.assertEqual(path, [])
                self.assertEqual(visited, {(0, 0), (0, 1), (0, 2)})

    def test_equal_endpoints_return_single_position_and_no_expansions(self):
        for solver in (bfs, a_star):
            with self.subTest(solver=solver.__name__):
                self.assertEqual(solver((0, 0), (0, 0), set(), 1, 1), ([(0, 0)], set()))

    def test_single_row_and_single_column(self):
        for solver in (bfs, a_star):
            for rows, cols, goal in ((1, 5, (0, 4)), (5, 1, (4, 0))):
                with self.subTest(solver=solver.__name__, shape=(rows, cols)):
                    path, _ = solver((0, 0), goal, set(), rows, cols)
                    self.assertEqual(len(path), 5)
                    self.assert_valid_path(path, (0, 0), goal, set(), rows, cols, diagonal=False)

    def test_obstacles_accept_single_use_iterables(self):
        obstacles = {(1, 1), (1, 2)}
        for solver in (bfs, a_star):
            with self.subTest(solver=solver.__name__):
                actual = solver((0, 0), (2, 2), (cell for cell in obstacles), 3, 3)
                expected = solver((0, 0), (2, 2), obstacles, 3, 3)
                self.assertEqual(actual, expected)

    def test_search_does_not_modify_obstacles(self):
        for solver in (bfs, a_star):
            with self.subTest(solver=solver.__name__):
                obstacles = {(1, 1)}
                solver((0, 0), (2, 2), obstacles, 3, 3)
                self.assertEqual(obstacles, {(1, 1)})

    def test_visited_positions_are_valid_and_exclude_goal(self):
        obstacles = {(1, 1), (2, 1)}
        for solver in (bfs, a_star):
            with self.subTest(solver=solver.__name__):
                _, visited = solver((0, 0), (3, 3), obstacles, 4, 4)
                self.assertIsInstance(visited, set)
                self.assertIn((0, 0), visited)
                self.assertNotIn((3, 3), visited)
                self.assertTrue(visited.isdisjoint(obstacles))
                self.assertTrue(all(0 <= row < 4 and 0 <= col < 4 for row, col in visited))

    def test_invalid_dimensions_raise_value_error(self):
        for solver in (bfs, a_star):
            for rows, cols in ((0, 3), (3, 0), (-1, 3), (3, -1), (2.5, 3), (3, "3"), (True, 3)):
                with self.subTest(solver=solver.__name__, shape=(rows, cols)):
                    with self.assertRaises(ValueError):
                        solver((0, 0), (0, 1), set(), rows, cols)

    def test_invalid_endpoints_raise_value_error(self):
        invalid = (None, (), (0, 1, 2), (-1, 0), (3, 0), (0, 3), (0.5, 0), (False, 0))
        for solver in (bfs, a_star):
            for position in invalid:
                for endpoint in ("start", "goal"):
                    with self.subTest(solver=solver.__name__, position=position, endpoint=endpoint):
                        start = position if endpoint == "start" else (0, 0)
                        goal = position if endpoint == "goal" else (2, 2)
                        with self.assertRaises(ValueError):
                            solver(start, goal, set(), 3, 3)

    def test_endpoint_on_obstacle_raises_value_error(self):
        for solver in (bfs, a_star):
            for obstacle in ((0, 0), (2, 2)):
                with self.subTest(solver=solver.__name__, obstacle=obstacle):
                    with self.assertRaises(ValueError):
                        solver((0, 0), (2, 2), {obstacle}, 3, 3)

    def test_invalid_obstacle_raises_value_error(self):
        for solver in (bfs, a_star):
            for obstacle in ((-1, 1), (3, 0), (1.5, 1), (0,)):
                with self.subTest(solver=solver.__name__, obstacle=obstacle):
                    with self.assertRaises(ValueError):
                        solver((0, 0), (2, 2), [obstacle], 3, 3)

    def test_shortest_cost_matches_independent_dijkstra(self):
        """Inclui todas as barreiras 3x3 e mapas maiores com semente fixa."""
        cells = [cell for cell in product(range(3), repeat=2) if cell not in {(0, 0), (2, 2)}]
        cases = [
            (3, 3, {cell for index, cell in enumerate(cells) if mask & (1 << index)})
            for mask in range(1 << len(cells))
        ]
        generator = random.Random(2026)
        for _ in range(40):
            obstacles = {
                (row, col)
                for row in range(5)
                for col in range(5)
                if (row, col) not in {(0, 0), (4, 4)} and generator.random() < 0.3
            }
            cases.append((5, 5, obstacles))

        for case_index, (rows, cols, obstacles) in enumerate(cases):
            start, goal = (0, 0), (rows - 1, cols - 1)
            for diagonal in (False, True):
                with self.subTest(case=case_index, diagonal=diagonal):
                    expected = reference_cost(start, goal, obstacles, rows, cols, diagonal=diagonal)
                    path, _ = a_star(start, goal, obstacles, rows, cols, allow_diagonal=diagonal)
                    if expected is None:
                        self.assertEqual(path, [])
                    else:
                        actual = self.assert_valid_path(
                            path, start, goal, obstacles, rows, cols, diagonal=diagonal
                        )
                        self.assertEqual(actual, expected)
                    if not diagonal:
                        bfs_path, _ = bfs(start, goal, obstacles, rows, cols)
                        if expected is None:
                            self.assertEqual(bfs_path, [])
                        else:
                            self.assertEqual((len(bfs_path) - 1) * 10, expected)


if __name__ == "__main__":
    unittest.main()
