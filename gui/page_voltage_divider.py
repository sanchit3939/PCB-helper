"""Voltage Divider Calculator window."""
import tkinter as tk
from .base_calculator import BaseCalculator
from .theme import labeled_entry
from ..calculators import calculate_voltage_divider


class VoltageDividerWindow(BaseCalculator):

    def __init__(self, parent):
        self._vin_var  = tk.StringVar()
        self._vout_var = tk.StringVar()
        self._r1_var   = tk.StringVar()
        super().__init__(
            parent,
            title="Voltage Divider Calculator",
            subtitle="Unloaded resistive divider  •  Vout = Vin × R2 / (R1 + R2)",
        )

    def _build_inputs(self, c):
        labeled_entry(c, 0, "Input Voltage (Vin)",    "V", self._vin_var)
        labeled_entry(c, 1, "Desired Output (Vout)",  "V", self._vout_var)
        labeled_entry(c, 2, "R1",                     "Ω", self._r1_var)

    def _do_calculate(self):
        try:
            vin  = float(self._vin_var.get())
            vout = float(self._vout_var.get())
            r1   = float(self._r1_var.get())
        except ValueError:
            self._show_error("Please enter valid numbers in all fields.")
            return

        try:
            r = calculate_voltage_divider(vin, vout, r1)
        except ValueError as e:
            self._show_error(str(e))
            return

        self._show_results(
            [
                ("Input Voltage (Vin):",   f"{vin} V"),
                ("Desired Vout:",          f"{vout} V"),
                ("R1:",                    f"{r1} Ω"),
                ("Required R2:",           f"{r['r2_ohm']} Ω"),
                ("Actual Vout:",           f"{r['actual_vout_V']} V"),
                ("Divider Current:",       f"{round(r['divider_current_mA'], 4)} mA"),
            ],
            note=r["note"],
        )

    def _do_reset(self):
        self._vin_var.set("")
        self._vout_var.set("")
        self._r1_var.set("")
        super()._do_reset()
