"""
Trace Width Calculator
======================
Uses IPC-2221 standard formulas:
  Area (mils²) = (Current / (k * dT^0.44))^(1/0.725)
  Width (mils) = Area / (Thickness_oz * 1.378)

where k = 0.048 (internal), 0.024 (external) — imperial IPC constants
      dT = temperature rise (assumed 10°C default)

Result is an engineering estimate. Actual limits depend on
your PCB manufacturer's capabilities and thermal design.
"""

def calculate_trace_width(current_A: float, copper_oz: float, layer: str,
                           temp_rise_C: float = 10.0) -> dict:
    """
    Calculate recommended trace width.

    Parameters
    ----------
    current_A   : Current in Amperes
    copper_oz   : Copper thickness in oz (e.g. 1, 2)
    layer       : 'external' or 'internal'
    temp_rise_C : Allowable temperature rise in °C (default 10)

    Returns
    -------
    dict with keys:
        width_mm, width_mils, area_mils2, note
    """
    if current_A <= 0:
        raise ValueError("Current must be greater than 0 A.")
    if copper_oz <= 0:
        raise ValueError("Copper thickness must be greater than 0 oz.")
    if temp_rise_C <= 0:
        raise ValueError("Temperature rise must be greater than 0 °C.")

    layer = layer.lower().strip()
    if layer == "external":
        k = 0.048
    elif layer == "internal":
        k = 0.024
    else:
        raise ValueError("Layer must be 'external' or 'internal'.")

    # IPC-2221 formula
    area_mils2 = (current_A / (k * (temp_rise_C ** 0.44))) ** (1 / 0.725)

    # Copper thickness in mils: 1 oz ≈ 1.378 mils
    thickness_mils = copper_oz * 1.378
    width_mils = area_mils2 / thickness_mils

    # Convert to mm (1 mil = 0.0254 mm)
    width_mm = width_mils * 0.0254

    return {
        "width_mm": round(width_mm, 4),
        "width_mils": round(width_mils, 2),
        "area_mils2": round(area_mils2, 2),
        "note": (
            "⚠ Engineering estimate using IPC-2221. "
            "Verify with your PCB manufacturer's design rules."
        ),
    }
