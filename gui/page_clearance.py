"""Clearance Calculator window."""
import tkinter as tk
from .base_calculator import BaseCalculator
from .theme import labeled_entry
from ..calculators import calculate_clearance


class ClearanceWindow(BaseCalculator):

    def __init__(self, parent):
        self._voltage_var = tk.StringVar()
        super().__init__(
            parent,
            title="Clearance Calculator",
            subtitle="Conservative minimum PCB clearance (IPC-2221 worst-case)",
        )

    def _build_inputs(self, c):
        labeled_entry(c, 0, "Working Voltage (peak)", "V", self._voltage_var)

    def _do_calculate(self):
        try:
            voltage = float(self._voltage_var.get())
        except ValueError:
            self._show_error("Please enter a valid voltage (number).")
            return

        try:
            r = calculate_clearance(voltage)
        except ValueError as e:
            self._show_error(str(e))
            return

        self._show_results(
            [
                ("Input Voltage:",        f"{r['voltage_V']} V"),
                ("Min Clearance (mm):",   f"{r['clearance_mm']} mm"),
            ],
            note=r["note"],
        )

    def _do_reset(self):
        self._voltage_var.set("")
        super()._do_reset()
