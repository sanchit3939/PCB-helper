"""Resistor (LED current-limiting) Calculator window."""
import tkinter as tk
from .base_calculator import BaseCalculator
from .theme import labeled_entry
from ..calculators import calculate_resistor


class ResistorWindow(BaseCalculator):

    def __init__(self, parent):
        self._supply_var  = tk.StringVar()
        self._fwd_var     = tk.StringVar(value="2.0")
        self._current_var = tk.StringVar(value="20")
        super().__init__(
            parent,
            title="Resistor Calculator",
            subtitle="LED current-limiting resistor  •  E12 standard values",
        )

    def _build_inputs(self, c):
        labeled_entry(c, 0, "Supply Voltage (Vs)",    "V",  self._supply_var)
        labeled_entry(c, 1, "LED Forward Voltage (Vf)", "V", self._fwd_var)
        labeled_entry(c, 2, "Desired LED Current",    "mA", self._current_var)

    def _do_calculate(self):
        try:
            supply  = float(self._supply_var.get())
            fwd     = float(self._fwd_var.get())
            current = float(self._current_var.get())
        except ValueError:
            self._show_error("Please enter valid numbers in all fields.")
            return

        try:
            r = calculate_resistor(supply, fwd, current)
        except ValueError as e:
            self._show_error(str(e))
            return

        self._show_results(
            [
                ("Supply Voltage:",          f"{supply} V"),
                ("LED Forward Voltage:",     f"{fwd} V"),
                ("LED Current:",             f"{current} mA"),
                ("Voltage Drop (Vs − Vf):",  f"{r['voltage_drop_V']} V"),
                ("Exact Resistance:",        f"{r['exact_resistance_ohm']} Ω"),
                ("Nearest E12 Value:",       f"{r['standard_resistance_ohm']} Ω"),
                ("Power Dissipated:",        f"{round(r['power_W']*1000, 4)} mW"),
                ("Min Power Rating:",        f"{r['min_power_rating_W']} W"),
            ],
        )

    def _do_reset(self):
        self._supply_var.set("")
        self._fwd_var.set("2.0")
        self._current_var.set("20")
        super()._do_reset()
