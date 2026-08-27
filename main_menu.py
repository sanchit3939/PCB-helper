"""
PCB Helper — Main Menu Window
"""
import tkinter as tk
from .gui.theme import (
    BG, PANEL, ACCENT, ACCENT2, TEXT, TEXT_DIM, BORDER,
    FONT_TITLE, FONT_HEAD, FONT_LABEL, FONT_BTN, FONT_NOTE, FONT_SMALL,
    make_separator, make_card, get_logo_photo, set_window_icon,
)
from .gui.page_trace_width    import TraceWidthWindow
from .gui.page_via_size       import ViaSizeWindow
from .gui.page_clearance      import ClearanceWindow
from .gui.page_resistor       import ResistorWindow
from .gui.page_voltage_divider import VoltageDividerWindow


# ── Menu items ────────────────────────────────────────────────────────────────
MENU_ITEMS = [
    {
        "icon":    "⬛",   # unicode stand-in for trace
        "label":   "Trace Width Calculator",
        "desc":    "IPC-2221  •  External / Internal layers",
        "window":  TraceWidthWindow,
        "accent":  "#4F8EF7",
    },
    {
        "icon":    "○",
        "label":   "Via Size Calculator",
        "desc":    "Minimum drill diameter for a given current",
        "window":  ViaSizeWindow,
        "accent":  "#A78BFA",
    },
    {
        "icon":    "↔",
        "label":   "Clearance Calculator",
        "desc":    "Conservative PCB spacing by voltage",
        "window":  ClearanceWindow,
        "accent":  "#F59E0B",
    },
    {
        "icon":    "Ω",
        "label":   "Resistor Calculator",
        "desc":    "LED current-limiting  •  E12 standard values",
        "window":  ResistorWindow,
        "accent":  "#F97316",
    },
    {
        "icon":    "÷",
        "label":   "Voltage Divider Calculator",
        "desc":    "Calculate R2 from Vin, Vout and R1",
        "window":  VoltageDividerWindow,
        "accent":  "#6CEFB8",
    },
]


class MainMenu(tk.Tk):

    def __init__(self):
        super().__init__()
        self.title("PCB Helper")
        self.configure(bg=BG)
        self.resizable(False, False)
        set_window_icon(self)
        self._build_ui()
        self._center_window()

    def _center_window(self):
        self.update_idletasks()
        w = self.winfo_reqwidth()
        h = self.winfo_reqheight()
        sw = self.winfo_screenwidth()
        sh = self.winfo_screenheight()
        x = (sw - w) // 2
        y = (sh - h) // 2
        self.geometry(f"+{x}+{y}")

    def _build_ui(self):
        # ── App header ────────────────────────────────────────────────────
        hdr = tk.Frame(self, bg=BG)
        hdr.pack(fill="x", padx=32, pady=(24, 0))

        top_row = tk.Frame(hdr, bg=BG)
        top_row.pack(anchor="w")

        # Display Logo
        logo_photo = get_logo_photo("logo_icon_48.png")
        if logo_photo:
            logo_lbl = tk.Label(top_row, image=logo_photo, bg=BG)
            logo_lbl.image = logo_photo
            logo_lbl.pack(side="left", padx=(0, 14))

        text_col = tk.Frame(top_row, bg=BG)
        text_col.pack(side="left", fill="y")

        tk.Label(text_col, text="PCB Helper", font=FONT_TITLE,
                 fg=ACCENT, bg=BG).pack(anchor="w")
        tk.Label(
            text_col,
            text="Common PCB design calculations — quick & reliable",
            font=FONT_NOTE, fg=TEXT_DIM, bg=BG,
        ).pack(anchor="w", pady=(2, 0))

        make_separator(self).pack(fill="x", padx=32, pady=(14, 0))

        tk.Label(self, text="Select a Calculator", font=FONT_HEAD,
                 fg=TEXT, bg=BG).pack(anchor="w", padx=32, pady=(16, 8))

        # ── Menu cards ────────────────────────────────────────────────────
        card_frame = tk.Frame(self, bg=BG)
        card_frame.pack(padx=28, pady=(0, 8))

        for item in MENU_ITEMS:
            self._make_menu_card(card_frame, item)

        # ── Footer ────────────────────────────────────────────────────────
        make_separator(self).pack(fill="x", padx=32, pady=(8, 0))
        tk.Label(
            self,
            text="All results are engineering estimates. "
                 "Always verify with your PCB manufacturer.",
            font=FONT_SMALL, fg=TEXT_DIM, bg=BG,
        ).pack(pady=(6, 16))

    def _make_menu_card(self, parent, item: dict):
        card = tk.Frame(
            parent, bg=PANEL, cursor="hand2",
            highlightbackground=BORDER, highlightthickness=1,
        )
        card.pack(fill="x", pady=5)

        # Left accent stripe
        stripe = tk.Frame(card, bg=item["accent"], width=4)
        stripe.pack(side="left", fill="y")

        # Content
        inner = tk.Frame(card, bg=PANEL)
        inner.pack(side="left", fill="both", expand=True,
                   padx=(14, 16), pady=12)

        # Icon + label row
        top = tk.Frame(inner, bg=PANEL)
        top.pack(fill="x")
        tk.Label(top, text=item["icon"], font=("Segoe UI", 15),
                 fg=item["accent"], bg=PANEL).pack(side="left")
        tk.Label(top, text=f"  {item['label']}", font=FONT_HEAD,
                 fg=TEXT, bg=PANEL).pack(side="left")

        # Description
        tk.Label(inner, text=item["desc"], font=FONT_SMALL,
                 fg=TEXT_DIM, bg=PANEL, anchor="w").pack(anchor="w",
                                                          pady=(2, 0))

        # Arrow
        tk.Label(card, text="›", font=("Segoe UI", 20, "bold"),
                 fg=item["accent"], bg=PANEL).pack(side="right", padx=14)

        # Bind click + hover
        window_cls = item["window"]
        accent     = item["accent"]

        def on_enter(e, c=card, a=accent):
            c.configure(bg=a, highlightbackground=a)
            for child in c.winfo_children():
                _set_bg_recursive(child, a)

        def on_leave(e, c=card):
            c.configure(bg=PANEL, highlightbackground=BORDER)
            for child in c.winfo_children():
                _set_bg_recursive(child, PANEL)

        def on_click(e, cls=window_cls):
            cls(self)

        for widget in [card] + _all_children(card):
            widget.bind("<Enter>", on_enter)
            widget.bind("<Leave>", on_leave)
            widget.bind("<Button-1>", on_click)


def _all_children(widget):
    children = list(widget.winfo_children())
    for child in list(children):
        children.extend(_all_children(child))
    return children


def _set_bg_recursive(widget, color):
    try:
        widget.configure(bg=color)
    except tk.TclError:
        pass
    for child in widget.winfo_children():
        _set_bg_recursive(child, color)
