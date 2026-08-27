"""Trace Width Calculator window."""
import tkinter as tk
from tkinter import ttk
from .base_calculator import BaseCalculator
from .theme import PANEL, TEXT_DIM, FONT_LABEL, labeled_entry
from ..calculators import calculate_trace_width


class TraceWidthWindow(BaseCalculator):

    def __init__(self, parent):
        self._current_var  = tk.StringVar()
        self._copper_var   = tk.StringVar()
        self._layer_var    = tk.StringVar(value="External")
        self._temp_var     = tk.StringVar(value="10")
        super().__init__(
            parent,
            title="Trace Width Calculator",
            subtitle="IPC-2221 based estimate — external & internal layers",
        )

    def _build_inputs(self, c):
        labeled_entry(c, 0, "Current", "A", self._current_var)
        labeled_entry(c, 1, "Copper Thickness", "oz", self._copper_var)
        labeled_entry(c, 2, "Temp Rise (ΔT)", "°C", self._temp_var)

        # Layer dropdown
        tk.Label(c, text="Layer", font=FONT_LABEL,
                 fg=TEXT_DIM, bg=PANEL, anchor="w").grid(
            row=3, column=0, sticky="w", padx=(0, 8), pady=5)
        opt = tk.OptionMenu(c, self._layer_var, "External", "Internal")
        opt.config(bg=PANEL, fg=TEXT_DIM, activebackground=PANEL,
                   font=FONT_LABEL, relief="flat", bd=0, highlightthickness=0)
        opt["menu"].config(bg=PANEL, fg=TEXT_DIM, font=FONT_LABEL)
        opt.grid(row=3, column=1, sticky="w", pady=5)

    def _do_calculate(self):
        try:
            current = float(self._current_var.get())
            copper  = float(self._copper_var.get())
            temp    = float(self._temp_var.get())
            layer   = self._layer_var.get()
        except ValueError:
            self._show_error("Please enter valid numbers in all fields.")
            return

        try:
            r = calculate_trace_width(current, copper, layer, temp)
        except ValueError as e:
            self._show_error(str(e))
            return

        self._show_results(
            [
                ("Input Current:",        f"{current} A"),
                ("Copper Thickness:",     f"{copper} oz"),
                ("Layer:",                layer),
                ("Temperature Rise:",     f"{temp} °C"),
                ("Cross-section Area:",   f"{r['area_mils2']} mils²"),
                ("Trace Width (mils):",   f"{r['width_mils']} mils"),
                ("Trace Width (mm):",     f"{r['width_mm']} mm"),
            ],
            note=r["note"],
        )

    def _do_reset(self):
        self._current_var.set("")
        self._copper_var.set("")
        self._temp_var.set("10")
        self._layer_var.set("External")
        super()._do_reset()
