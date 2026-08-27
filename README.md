<div align="center">

<img src="assets/logo_transparent.png" alt="PCB Helper Logo" width="160" />

# PCB Helper

**A modern, desktop GUI utility for rapid, reliable Printed Circuit Board (PCB) calculations.**

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg)]()
[![IPC Standard](https://img.shields.io/badge/standard-IPC--2221-green.svg)](https://www.ipc.org/)

</div>

---

## ⚡ Overview

**PCB Helper** is a lightweight, dark-themed desktop application built with Python and Tkinter. Designed for hardware engineers, PCB designers, embedded developers, and electronics hobbyists, it brings essential PCB design formulas into an intuitive single-window toolkit.

Whether sizing high-current traces according to **IPC-2221** standards, estimating via current capacity, choosing conservative creeping clearances by voltage, or calculating LED current-limiting resistors, PCB Helper gives fast and accurate results.

---

## 🧮 Built-In Calculators

### 1. 📏 Trace Width Calculator (IPC-2221)
* Calculates minimum required trace width and cross-sectional area based on current, allowable temperature rise ($\Delta T$), copper thickness, and layer type (External vs Internal).
* **Formula:**
  $$\text{Area } (\text{mils}^2) = \left( \frac{I}{k \cdot \Delta T^{0.44}} \right)^{\frac{1}{0.725}}$$
  *(where $k = 0.048$ for external layers, $0.024$ for internal layers)*

---

### 2. 🕳️ Via Size & Current Capacity Calculator
* Estimates minimum drill diameter and current capacity per via based on thermal and current constraints.
* Recommends via counts for high-current power planes using standard $0.3\text{ mm}$ drill sizes.

---

### 3. ↔️ Voltage Clearance & Creepage Calculator
* Direct reference lookup for conservative voltage-based PCB clearances based on **IPC-2221 (Table 6-1)**.
* Supports peak working voltages up to $4000\text{ V}$.

---

### 4. 🔌 LED & Current-Limiting Resistor Calculator
* Computes exact resistor values for LED current limiting and maps them to the nearest standard **E12 resistor series** ($10\% / 5\%$ tolerance values).
* Calculates power dissipation ($P = I^2 R$) and suggests minimum resistor power ratings with a $50\%$ safety derating margin.

---

### 5. ⚡ Voltage Divider Calculator
* Quickly calculates target lower resistor ($R_2$) given input voltage ($V_{\text{in}}$), desired output voltage ($V_{\text{out}}$), and upper resistor ($R_1$).
* Displays actual divider current draw to avoid excessive loading effects on preceding stages.

---

## 🎨 UI & Aesthetics

- **Sleek Dark Theme:** Custom-styled Tkinter UI tailored with a high-contrast dark color palette.
- **Interactive Cards:** Hover animations and responsive visual accents for quick selection.
- **Modal Architecture:** Individual calculators open as focused floating windows for side-by-side workflow comparison.

---

## 🚀 Quick Start & Installation

### Prerequisites
- **Python 3.8+** (Tkinter is included in standard Python installers for Windows and macOS. On Linux, ensure `python3-tk` is installed).

### Installation & Run

1. **Clone the Repository:**
   ```bash
   git clone https://github.com/sanchit3939/pcb_helper.git
   cd pcb_helper
   ```

2. **Run the Application:**
   ```bash
   python run.py
   ```
   *(Or on Windows: `py run.py`)*

---

## 📁 Repository Structure

```
pcb_helper/
├── assets/                 # Icons, logos, and header imagery
│   ├── logo_transparent.png
│   └── logo.ico
├── calculators/            # Core pure-python calculation engines
│   ├── trace_width.py
│   ├── via_size.py
│   ├── clearance.py
│   ├── resistor.py
│   └── voltage_divider.py
├── gui/                    # Tkinter UI pages, base components, and dark theme
│   ├── theme.py
│   ├── base_calculator.py
│   ├── page_trace_width.py
│   ├── page_via_size.py
│   ├── page_clearance.py
│   ├── page_resistor.py
│   └── page_voltage_divider.py
├── main_menu.py            # Main application window & menu card launcher
├── run.py                  # Entry point runner script
├── .gitignore
├── LICENSE
└── README.md
```

---

## ⚠️ Disclaimer

All calculation results are engineering estimates based on mathematical models and industry standard equations (e.g. IPC-2221). Actual thermal and current limits may vary depending on PCB manufacturing stackup, substrate material (FR-4, aluminum, Rogers), copper plating thickness, enclosure airflow, and safety standards. Always verify critical design dimensions with your PCB manufacturer.

---

## 📜 License

Distributed under the **MIT License**. See [`LICENSE`](LICENSE) for details.

---

<div align="center">

Made with ❤️ by [Sanchit](https://github.com/sanchit3939)

</div>
