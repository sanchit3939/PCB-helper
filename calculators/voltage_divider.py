"""
Voltage Divider Calculator
===========================
Formula:
    Vout = Vin × R2 / (R1 + R2)

Rearranged for R2:
    R2 = R1 × Vout / (Vin - Vout)

Divider current:
    I = Vin / (R1 + R2)
"""


def calculate_voltage_divider(vin: float, vout: float, r1: float) -> dict:
    """
    Calculate voltage divider R2.

    Parameters
    ----------
    vin  : Input voltage (V)
    vout : Desired output voltage (V)
    r1   : Known top resistor (Ω)

    Returns
    -------
    dict with keys:
        r2_ohm, actual_vout_V, divider_current_mA, note
    """
    if vin <= 0:
        raise ValueError("Input voltage (Vin) must be > 0 V.")
    if vout <= 0:
        raise ValueError("Output voltage (Vout) must be > 0 V.")
    if vout >= vin:
        raise ValueError("Output voltage must be less than input voltage.")
    if r1 <= 0:
        raise ValueError("R1 must be > 0 Ω.")

    r2 = (r1 * vout) / (vin - vout)
    actual_vout = vin * r2 / (r1 + r2)
    current_A = vin / (r1 + r2)
    current_mA = current_A * 1000.0

    return {
        "r2_ohm": round(r2, 4),
        "actual_vout_V": round(actual_vout, 6),
        "divider_current_mA": round(current_mA, 6),
        "note": (
            "⚠ Unloaded divider. Load current will shift Vout. "
            "Choose R1, R2 << load resistance for accuracy."
        ),
    }
