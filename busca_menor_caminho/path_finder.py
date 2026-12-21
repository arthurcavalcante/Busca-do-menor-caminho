"""Controles de busca e apresentação dos resultados no Jupyter."""

from collections.abc import Callable, Iterable
from html import escape

from IPython.display import display
from ipywidgets import widgets

from .algorithms import a_star, bfs
from .algorithms.common import DIAGONAL_COST, Position, SearchResult
from .colors import Colors
from .interface import Interface


class PathFinder(Interface):
    """Permite comparar BFS e A* sobre o mesmo mapa editável."""

    def __init__(self, shape: tuple[int, int] = (10, 10)) -> None:
        super().__init__(shape)
        self.last_path: list[Position] = []
        self.visited_positions: set[Position] = set()
        self.status = widgets.HTML()
        self.find_button = widgets.Button(
            description="Buscar com A*", button_style="success"
        )
        self.find_button_bfs = widgets.Button(
            description="Buscar com BFS", button_style="success"
        )
        self.clear_button = widgets.Button(description="Limpar resultado")
        self.reset_button = widgets.Button(description="Reiniciar mapa")
        self.diagonal_checkbox = widgets.Checkbox(
            value=True,
            description="Permitir diagonais no A*",
            indent=False,
            layout=widgets.Layout(width="auto"),
        )
        self.find_button.on_click(self.search)
        self.find_button_bfs.on_click(self.search_bfs)
        self.clear_button.on_click(self.clear)
        self.reset_button.on_click(self.reset)
        self.diagonal_checkbox.observe(self.clear, names="value")

        controls = widgets.HBox(
            [
                self.find_button,
                self.find_button_bfs,
                self.clear_button,
                self.reset_button,
            ],
            layout=widgets.Layout(flex_flow="row wrap"),
        )
        legend = widgets.HTML(
            "<b>Legenda:</b> verde (I): início · azul (F): destino · "
            "preto (#): obstáculo · vermelho: caminho · amarelo: visitado"
        )
        self.widget = widgets.VBox(
            [legend, self.map_widget, self.diagonal_checkbox, controls, self.status]
        )
        self._update_selection_message()

    def _update_selection_message(self) -> None:
        if self.start_pos is None:
            message = "Clique em uma célula para definir o início."
        elif self.goal_pos is None:
            message = "Clique em outra célula para definir o destino."
        else:
            message = (
                "Clique nas outras células para adicionar ou remover obstáculos. "
                "Escolha um algoritmo para buscar o caminho."
            )
        self.status.value = message

    def on_select_position(self, pos: Position, button: widgets.Button) -> None:
        """Invalida o resultado anterior sempre que o mapa é alterado."""
        if button.disabled or pos in (self.start_pos, self.goal_pos):
            return
        super().on_select_position(pos, button)
        self.clear()

    def clear(self, *_args: object) -> None:
        """Limpa o resultado, preservando início, destino e obstáculos."""
        self.last_path = []
        self.visited_positions = set()
        self.render_map()
        self.enable_buttons()
        self._update_selection_message()

    def reset(self, *_args: object) -> None:
        """Apaga o mapa; o próximo clique passa a definir um novo início."""
        self.start_pos = None
        self.goal_pos = None
        self.obstacles.clear()
        self.clear()

    def set_path(self, path: Iterable[Position]) -> None:
        """Destaca o caminho preservando as cores dos extremos."""
        for row, col in path:
            pos = (row, col)
            if pos not in (self.start_pos, self.goal_pos) and pos not in self.obstacles:
                button = self.buttons[row][col]
                button.style.button_color = Colors.PATH
                button.style.text_color = "white"
                button.description = "•"

    def set_visited(self, visited: Iterable[Position]) -> None:
        """Destaca posições expandidas que não pertencem ao caminho."""
        for row, col in visited:
            pos = (row, col)
            button = self.buttons[row][col]
            if (
                pos not in (self.start_pos, self.goal_pos)
                and pos not in self.obstacles
                and button.style.button_color != Colors.PATH
            ):
                button.style.button_color = Colors.VISITED
                button.style.text_color = "black"
                button.description = "·"

    def _run_search(
        self, algorithm: Callable[..., SearchResult], name: str, **options: bool
    ) -> list[Position]:
        self.clear()
        if self.start_pos is None or self.goal_pos is None:
            self.status.value = "Defina o início e o destino antes de buscar."
            return []

        self.disable_buttons()
        try:
            path, visited = algorithm(
                self.start_pos,
                self.goal_pos,
                self.obstacles,
                self.n_rows,
                self.n_cols,
                **options,
            )
        except ValueError as error:
            self.status.value = escape(str(error))
            return []
        finally:
            self.enable_buttons()

        self.last_path = path
        self.visited_positions = visited
        self.set_visited(visited)
        self.set_path(path)
        if not path:
            self.status.value = (
                f"<b>{name}:</b> nenhum caminho encontrado. "
                f"Posições expandidas: {len(visited)}."
            )
            return []

        cost = sum(
            DIAGONAL_COST if y1 != y2 and x1 != x2 else 1.0
            for (y1, x1), (y2, x2) in zip(path, path[1:])
        )
        cost_text = f"{cost:.1f}".replace(".", ",")
        self.status.value = (
            f"<b>{name}:</b> caminho encontrado. Passos: {len(path) - 1}. "
            f"Custo: {cost_text}. Posições expandidas: {len(visited)}."
        )
        return path

    def search(self, *_args: object) -> list[Position]:
        """Executa A* com a configuração atual de diagonais."""
        return self._run_search(
            a_star, "A*", allow_diagonal=self.diagonal_checkbox.value
        )

    def search_bfs(self, *_args: object) -> list[Position]:
        """Executa BFS com movimentos nas quatro direções ortogonais."""
        return self._run_search(bfs, "BFS")

    def start(self) -> None:
        """Exibe grade, controles e mensagens em uma célula do Jupyter."""
        display(self.widget)

