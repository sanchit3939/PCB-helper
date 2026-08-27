"""
Via Size Calculator
===================
Simple current-carrying capacity estimate for vias.

Approximation:
  Via current capacity ≈ 1.25 * (drill_dia_mm)^1.35   (external/plated)

We rearrange to find minimum drill diameter for a given current.
This is a simplified rule-of-thumb; actual capacity depends on via
plating thickness, aspect ratio, and manufacturer specs.

drill_mm ≈ (current / 1.25) ^ (1 / 1.35)
"""
import math


def calculate_via_size(current_A: float, num_vias: int) -> dict:
    """
    Estimate minimum via drill diameter.

    Parameters
    ----------
    current_A : Total current in Amperes
    num_vias  : Number of vias sharing the current

    Returns
    -------
    dict with keys:
        min_drill_mm, min_drill_suggested_mm, current_per_via,
        suggested_vias, note
    """
    if current_A <= 0:
        raise ValueError("Current must be greater than 0 A.")
    if num_vias < 1 or not isinstance(num_vias, int):
        raise ValueError("Number of vias must be a positive integer.")

    current_per_via = current_A / num_vias

    # Minimum drill diameter per via
    min_drill_mm = (current_per_via / 1.25) ** (1 / 1.35)
    min_drill_mm = max(min_drill_mm, 0.2)   # practical floor

    # Suggest a rounded-up standard size (0.1 mm steps)
    suggested_drill_mm = math.ceil(min_drill_mm * 10) / 10

    # How many vias needed if using 0.3 mm drill (very common fab min)
    std_drill = 0.3
    capacity_per_std_via = 1.25 * (std_drill ** 1.35)
    suggested_vias = math.ceil(current_A / capacity_per_std_via)
    suggested_vias = max(suggested_vias, 1)

    return {
        "min_drill_mm": round(min_drill_mm, 3),
        "suggested_drill_mm": round(suggested_drill_mm, 2),
        "current_per_via": round(current_per_via, 4),
        "suggested_vias_at_0_3mm": suggested_vias,
        "note": (
            "⚠ Simplified rule-of-thumb. Check your manufacturer's "
            "via plating specs and aspect-ratio limits."
        ),
    }
