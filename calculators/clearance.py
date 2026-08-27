"""
Clearance Calculator
====================
Conservative clearance look-up based on voltage.

Reference: simplified from IPC-2221 Table 6-1 (internal/external,
coated/uncoated — most conservative values used here).

For serious designs always verify against your applicable standard
(IPC-2221, IEC 60950, UL, etc.) and manufacturing capabilities.
"""

# (max_voltage_V, clearance_mm)  — sorted ascending
_TABLE = [
    (15,    0.1),
    (30,    0.1),
    (50,    0.6),
    (100,   0.6),
    (150,   0.6),
    (170,   1.25),
    (250,   1.25),
    (300,   1.25),
    (500,   2.5),
    (1000,  5.0),
    (2000,  10.0),
    (4000,  20.0),
    (float("inf"), None),   # sentinel
]


def calculate_clearance(voltage_V: float) -> dict:
    """
    Return conservative minimum PCB clearance for a given voltage.

    Parameters
    ----------
    voltage_V : Peak working voltage in Volts

    Returns
    -------
    dict with keys:
        voltage_V, clearance_mm, note
    """
    if voltage_V < 0:
        raise ValueError("Voltage must be 0 V or greater.")

    clearance_mm = None
    for max_v, clr in _TABLE:
        if voltage_V <= max_v:
            clearance_mm = clr
            break

    if clearance_mm is None:
        raise ValueError(
            "Voltage exceeds 4000 V — this tool covers up to 4 kV only."
        )

    return {
        "voltage_V": voltage_V,
        "clearance_mm": clearance_mm,
        "note": (
            "⚠ Conservative estimate (IPC-2221 worst-case). "
            "Always verify against your applicable safety standard "
            "and PCB coating status."
        ),
    }
