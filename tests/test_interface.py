"""Testes funcionais dos controles com widgets reais, quando instalados."""

import importlib.util
import unittest


HAS_WIDGETS = importlib.util.find_spec("ipywidgets") is not None

if HAS_WIDGETS:
    from ipywidgets import Widget

    from busca_menor_caminho.colors import Colors
    from busca_menor_caminho.path_finder import PathFinder


@unittest.skipUnless(HAS_WIDGETS, "Instale o extra notebook para testar a interface.")
class InterfaceTests(unittest.TestCase):
    """Exercita cliques e alterações do mapa sem exigir um navegador."""

    def setUp(self):
        self.finder = PathFinder(shape=(4, 4))

    def tearDown(self):
        # Fecha somente a subárvore criada por este teste, incluindo estilos e
        # layouts. Não interfere em widgets de outras instâncias ou testes.
        pending = [self.finder.widget]
        collected = []
        seen = set()
        while pending:
            widget = pending.pop()
            if id(widget) in seen:
                continue
            seen.add(id(widget))
            collected.append(widget)
            pending.extend(getattr(widget, "children", ()))
            for attribute in ("layout", "style"):
                child = getattr(widget, attribute, None)
                if isinstance(child, Widget):
                    pending.append(child)
        for widget in reversed(collected):
            widget.close()

    def click_cell(self, row, col):
        self.finder.buttons[row][col].click()

    def select_endpoints(self):
        self.click_cell(0, 0)
        self.click_cell(3, 3)

    def assert_endpoints_preserved(self):
        self.assertEqual(self.finder.start_pos, (0, 0))
        self.assertEqual(self.finder.goal_pos, (3, 3))
        self.assertEqual(self.finder.buttons[0][0].style.button_color, Colors.START)
        self.assertEqual(self.finder.buttons[3][3].style.button_color, Colors.GOAL)
        self.assertTrue(self.finder.obstacles.isdisjoint({(0, 0), (3, 3)}))

    def assert_result_cleared(self):
        self.assertEqual(self.finder.last_path, [])
        self.assertEqual(self.finder.visited_positions, set())
        for row in self.finder.buttons:
            for button in row:
                self.assertNotIn(button.style.button_color, (Colors.PATH, Colors.VISITED))
                self.assertFalse(button.disabled)

    def test_selection_requires_distinct_endpoints_and_protects_them(self):
        self.click_cell(0, 0)
        self.click_cell(0, 0)
        self.assertEqual(self.finder.start_pos, (0, 0))
        self.assertIsNone(self.finder.goal_pos)
        self.click_cell(3, 3)
        self.click_cell(0, 0)
        self.click_cell(3, 3)
        self.assert_endpoints_preserved()
        self.assertEqual(self.finder.obstacles, set())

    def test_clicking_obstacles_toggles_only_selected_cells(self):
        self.select_endpoints()
        self.click_cell(1, 1)
        self.click_cell(1, 2)
        self.assertEqual(self.finder.obstacles, {(1, 1), (1, 2)})
        self.assertEqual(self.finder.buttons[1][1].style.button_color, Colors.OBSTACLE)
        self.click_cell(1, 1)
        self.assertEqual(self.finder.obstacles, {(1, 2)})
        self.assertIsNone(self.finder.buttons[1][1].style.button_color)
        self.assert_endpoints_preserved()

    def test_search_without_endpoints_returns_empty_result_and_message(self):
        for search in (self.finder.search, self.finder.search_bfs):
            with self.subTest(algorithm=search.__name__, stage="empty"):
                self.assertEqual(search(), [])
                self.assertIn("Defina o início e o destino", self.finder.status.value)
                self.assert_result_cleared()
        self.click_cell(0, 0)
        for search in (self.finder.search, self.finder.search_bfs):
            with self.subTest(algorithm=search.__name__, stage="start_only"):
                self.assertEqual(search(), [])
                self.assertIn("Defina o início e o destino", self.finder.status.value)
                self.assert_result_cleared()

    def test_search_buttons_show_cost_and_preserve_endpoint_colors(self):
        self.select_endpoints()
        for button, cost, steps in (
            (self.finder.find_button_bfs, "6,0", 6),
            (self.finder.find_button, "4,2", 3),
        ):
            with self.subTest(button=button.description):
                button.click()
                self.assertEqual(self.finder.last_path[0], (0, 0))
                self.assertEqual(self.finder.last_path[-1], (3, 3))
                self.assertEqual(len(self.finder.last_path) - 1, steps)
                self.assertIn(f"Custo: {cost}", self.finder.status.value)
                self.assertIn("caminho encontrado", self.finder.status.value)
                self.assertIn((0, 0), self.finder.visited_positions)
                self.assertNotIn((3, 3), self.finder.visited_positions)
                self.assert_endpoints_preserved()
                for row, col in self.finder.last_path[1:-1]:
                    self.assertEqual(self.finder.buttons[row][col].style.button_color, Colors.PATH)

    def test_editing_after_search_clears_result_and_keeps_grid_editable(self):
        self.select_endpoints()
        self.finder.find_button_bfs.click()
        self.assertTrue(self.finder.last_path)
        self.assertTrue(self.finder.visited_positions)
        self.assertTrue(all(not button.disabled for row in self.finder.buttons for button in row))
        self.click_cell(1, 1)
        self.assertEqual(self.finder.obstacles, {(1, 1)})
        self.assert_result_cleared()
        self.assert_endpoints_preserved()
        self.assertEqual(self.finder.buttons[1][1].style.button_color, Colors.OBSTACLE)

    def test_clear_button_preserves_map(self):
        self.select_endpoints()
        self.click_cell(1, 1)
        self.finder.find_button.click()
        self.assertTrue(self.finder.last_path)
        self.finder.clear_button.click()
        self.assert_result_cleared()
        self.assert_endpoints_preserved()
        self.assertEqual(self.finder.obstacles, {(1, 1)})
        self.assertEqual(self.finder.buttons[1][1].style.button_color, Colors.OBSTACLE)

    def test_reset_button_erases_map_and_allows_new_selection(self):
        self.select_endpoints()
        self.click_cell(1, 1)
        self.finder.find_button.click()
        self.finder.reset_button.click()
        self.assertIsNone(self.finder.start_pos)
        self.assertIsNone(self.finder.goal_pos)
        self.assertEqual(self.finder.obstacles, set())
        self.assert_result_cleared()
        self.assertTrue(
            all(button.style.button_color is None for row in self.finder.buttons for button in row)
        )
        self.click_cell(2, 1)
        self.assertEqual(self.finder.start_pos, (2, 1))
        self.assertIsNone(self.finder.goal_pos)

    def test_disabling_diagonals_clears_result_and_matches_bfs_cost(self):
        self.select_endpoints()
        self.finder.find_button.click()
        self.assertTrue(self.finder.last_path)
        self.finder.diagonal_checkbox.value = False
        self.assert_result_cleared()
        self.finder.find_button.click()
        a_star_path = list(self.finder.last_path)
        self.assertIn("Custo: 6,0", self.finder.status.value)
        for previous, current in zip(a_star_path, a_star_path[1:]):
            self.assertEqual(abs(current[0] - previous[0]) + abs(current[1] - previous[1]), 1)
        self.finder.find_button_bfs.click()
        self.assertEqual(len(self.finder.last_path), len(a_star_path))
        self.assertIn("Custo: 6,0", self.finder.status.value)
        self.assert_endpoints_preserved()

    def test_unreachable_goal_shows_message_without_disabling_grid(self):
        self.select_endpoints()
        for col in range(4):
            self.click_cell(1, col)
        for button in (self.finder.find_button, self.finder.find_button_bfs):
            with self.subTest(button=button.description):
                button.click()
                self.assertEqual(self.finder.last_path, [])
                self.assertIn("nenhum caminho encontrado", self.finder.status.value)
                self.assertTrue(self.finder.visited_positions)
                self.assertTrue(
                    all(not cell.disabled for row in self.finder.buttons for cell in row)
                )
                self.assert_endpoints_preserved()
                for col in range(4):
                    self.assertEqual(self.finder.buttons[1][col].style.button_color, Colors.OBSTACLE)


if __name__ == "__main__":
    unittest.main()
