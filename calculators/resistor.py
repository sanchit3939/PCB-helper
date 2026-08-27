"""
Resistor Calculator (LED current-limiting)
==========================================
Formula:
    R = (Vs - Vf) / I

where
    Vs = supply voltage (V)
    Vf = LED forward voltage (V)
    I  = desired LED current (A)

Power dissipated in resistor:
    P = I² × R   (or equivalently (Vs - Vf) × I)

Standard E12 resistor series used for nearest-value suggestion.
"""
import math

# E12 series multipliers (1.0 to < 10.0)
_E12 = [1.0, 1.2, 1.5, 1.8, 2.2, 2.7, 3.3, 3.9, 4.7, 5.6, 6.8, 8.2]

# Standard power ratings (W)
_POWER_RATINGS = [0.063, 0.125, 0.25, 0.5, 1.0, 2.0, 5.0]


def _nearest_e12(resistance_ohm: float) -> float:
    """Return nearest E12 standard resistor value."""
    if resistance_ohm <= 0:
        return resistance_ohm
    decade = 10 ** math.floor(math.log10(resistance_ohm))
    mantissa = resistance_ohm / decade
    nearest = min(_E12, key=lambda v: abs(v - mantissa))
    return round(nearest * decade, 3)


def _min_power_rating(power_W: float) -> float:
    """Return next standard power rating above the given power."""
    for rating in _POWER_RATINGS:
        if rating >= power_W * 1.5:   # 50 % derating margin
            return rating
    return _POWER_RATINGS[-1]


def calculate_resistor(supply_V: float, forward_V: float,
                        current_mA: float) -> dict:
    """
    Calculate LED current-limiting resistor.

    Parameters
    ----------
    supply_V    : Supply voltage (V)
    forward_V   : LED forward voltage (V)
    current_mA  : Desired LED current (mA)

    Returns
    -------
    dict with keys:
        exact_resistance_ohm, standard_resistance_ohm,
        power_W, min_power_rating_W, voltage_drop_V
    """
    if supply_V <= 0:
        raise ValueError("Supply voltage must be > 0 V.")
    if forward_V < 0:
        raise ValueError("Forward voltage must be ≥ 0 V.")
    if forward_V >= supply_V:
        raise ValueError("Forward voltage must be less than supply voltage.")
    if current_mA <= 0:
        raise ValueError("LED current must be > 0 mA.")

    current_A = current_mA / 1000.0
    voltage_drop = supply_V - forward_V
    exact_R = voltage_drop / current_A
    std_R = _nearest_e12(exact_R)
    power_W = (current_A ** 2) * exact_R
    min_rating = _min_power_rating(power_W)

    return {
        "voltage_drop_V": round(voltage_drop, 4),
        "exact_resistance_ohm": round(exact_R, 4),
        "standard_resistance_ohm": std_R,
        "power_W": round(power_W, 6),
        "min_power_rating_W": min_rating,
    }
