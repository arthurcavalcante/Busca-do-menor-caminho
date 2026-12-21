"""Grade interativa para selecionar início, destino e obstáculos no Jupyter."""

from functools import partial

from IPython.display import display
from ipywidgets import widgets

from .algorithms.common import Position, validate_dimensions
from .colors import Colors


class Interface:
    """Constrói a grade e mantém seu estado separado das cores dos botões."""

    def __init__(self, shape: tuple[int, int] = (10, 10)) -> None:
        if not isinstance(shape, tuple) or len(shape) != 2:
            raise ValueError("shape deve ser uma tupla (linhas, colunas).")
        self.n_rows, self.n_cols = shape
        validate_dimensions(self.n_rows, self.n_cols)

        self.start_pos: Position | None = None
        self.goal_pos: Position | None = None
        self.obstacles: set[Position] = set()
        self.buttons = [
            [
                widgets.Button(
                    tooltip=f"Linha {row}, coluna {col}",
                    layout=widgets.Layout(
                        width="42px", height="42px", min_width="42px", margin="1px"
                    ),
                )
                for col in range(self.n_cols)
            ]
            for row in range(self.n_rows)
        ]
        rows = [
            widgets.HBox(row, layout=widgets.Layout(width="max-content"))
            for row in self.buttons
        ]
        self.map_widget = widgets.VBox(
            rows, layout=widgets.Layout(overflow="auto", width="100%")
        )
        self.link_positions()

    def on_select_position(self, pos: Position, button: widgets.Button) -> None:
        """Define os extremos e depois alterna obstáculos a cada clique."""
        if button.disabled or pos in (self.start_pos, self.goal_pos):
            return
        if self.start_pos is None:
            self.start_pos = pos
        elif self.goal_pos is None:
            self.goal_pos = pos
        elif pos in self.obstacles:
            self.obstacles.remove(pos)
        else:
            self.obstacles.add(pos)
        self._paint_cell(pos)

    def link_positions(self) -> None:
        """Associa cada botão à sua coordenada (linha, coluna)."""
        for row, buttons in enumerate(self.buttons):
            for col, button in enumerate(buttons):
                button.on_click(partial(self.on_select_position, (row, col)))

    def _paint_cell(self, pos: Position) -> None:
        row, col = pos
        button = self.buttons[row][col]
        if pos == self.start_pos:
            color, label = Colors.START, "I"
        elif pos == self.goal_pos:
            color, label = Colors.GOAL, "F"
        elif pos in self.obstacles:
            color, label = Colors.OBSTACLE, "#"
        else:
            color, label = None, ""
        button.style.button_color = color
        button.style.text_color = "white" if color else None
        button.description = label

    def render_map(self) -> None:
        """Redesenha apenas início, destino e obstáculos, sem o resultado."""
        for row in range(self.n_rows):
            for col in range(self.n_cols):
                self._paint_cell((row, col))

    def disable_buttons(self) -> None:
        """Desabilita temporariamente a edição da grade."""
        for row in self.buttons:
            for button in row:
                button.disabled = True

    def enable_buttons(self) -> None:
        """Habilita a edição da grade."""
        for row in self.buttons:
            for button in row:
                button.disabled = False

    def start(self) -> None:
        """Exibe a grade na saída de uma célula do Jupyter."""
        display(self.map_widget)

