"""Via Size Calculator window."""
import tkinter as tk
from .base_calculator import BaseCalculator
from .theme import labeled_entry
from ..calculators import calculate_via_size


class ViaSizeWindow(BaseCalculator):

    def __init__(self, parent):
        self._current_var = tk.StringVar()
        self._vias_var    = tk.StringVar(value="1")
        super().__init__(
            parent,
            title="Via Size Calculator",
            subtitle="Minimum via drill diameter estimate",
        )

    def _build_inputs(self, c):
        labeled_entry(c, 0, "Total Current", "A",       self._current_var)
        labeled_entry(c, 1, "Number of Vias", "count",  self._vias_var)

    def _do_calculate(self):
        try:
            current  = float(self._current_var.get())
            num_vias = int(self._vias_var.get())
        except ValueError:
            self._show_error("Please enter valid numbers (vias must be a whole number).")
            return

        try:
            r = calculate_via_size(current, num_vias)
        except ValueError as e:
            self._show_error(str(e))
            return

        self._show_results(
            [
                ("Total Current:",              f"{current} A"),
                ("Number of Vias:",             f"{num_vias}"),
                ("Current per Via:",            f"{r['current_per_via']} A"),
                ("Min Drill Dia (calc):",       f"{r['min_drill_mm']} mm"),
                ("Suggested Drill Dia:",        f"{r['suggested_drill_mm']} mm"),
                ("Vias needed @ 0.3 mm drill:", f"{r['suggested_vias_at_0_3mm']}"),
            ],
            note=r["note"],
        )

    def _do_reset(self):
        self._current_var.set("")
        self._vias_var.set("1")
        super()._do_reset()
