"""
Base class for all calculator windows.
Each calculator opens as a Toplevel window so the main menu stays visible.
"""
import tkinter as tk
from .theme import (
    BG, PANEL, ACCENT, ACCENT2, TEXT, TEXT_DIM, ERROR, SUCCESS, BORDER,
    FONT_TITLE, FONT_HEAD, FONT_LABEL, FONT_RESULT, FONT_NOTE, FONT_BTN,
    make_card, make_button, make_separator, get_logo_photo, set_window_icon,
)


class BaseCalculator(tk.Toplevel):
    """
    Shared scaffold for every calculator page.

    Sub-classes must implement:
        _build_inputs(container)  → populate input widgets
        _do_calculate()           → read inputs, call backend, display results
        _do_reset()               → clear all fields (calls _clear_results)
    """

    def __init__(self, parent, title: str, subtitle: str = ""):
        super().__init__(parent)
        self.title(title)
        self.configure(bg=BG)
        self.resizable(False, False)
        set_window_icon(self)
        self.grab_set()            # modal-ish – keeps focus on this window

        self._build_chrome(title, subtitle)

    # ── Window scaffold ───────────────────────────────────────────────────────

    def _build_chrome(self, title: str, subtitle: str):
        """Build the header, input card, result card and button row."""
        # ── Header ──────────────────────────────────────────────────────────
        hdr = tk.Frame(self, bg=BG)
        hdr.pack(fill="x", padx=28, pady=(20, 0))

        top_row = tk.Frame(hdr, bg=BG)
        top_row.pack(anchor="w")

        logo_photo = get_logo_photo("logo_icon_32.png")
        if logo_photo:
            logo_lbl = tk.Label(top_row, image=logo_photo, bg=BG)
            logo_lbl.image = logo_photo
            logo_lbl.pack(side="left", padx=(0, 10))

        text_col = tk.Frame(top_row, bg=BG)
        text_col.pack(side="left", fill="y")

        tk.Label(text_col, text=title, font=FONT_TITLE,
                 fg=ACCENT, bg=BG).pack(anchor="w")
        if subtitle:
            tk.Label(text_col, text=subtitle, font=FONT_NOTE,
                     fg=TEXT_DIM, bg=BG).pack(anchor="w", pady=(2, 0))

        make_separator(self).pack(fill="x", padx=28, pady=(12, 0))

        # ── Input card ──────────────────────────────────────────────────────
        in_card = make_card(self)
        in_card.pack(fill="x", padx=28, pady=(16, 0))
        in_card.columnconfigure(0, weight=1)

        tk.Label(in_card, text="Inputs", font=FONT_HEAD,
                 fg=TEXT, bg=PANEL).pack(anchor="w", padx=16, pady=(12, 4))
        make_separator(in_card).pack(fill="x", padx=16, pady=(0, 8))

        inner = tk.Frame(in_card, bg=PANEL)
        inner.pack(fill="x", padx=16, pady=(0, 12))
        inner.columnconfigure(1, weight=1)
        self._build_inputs(inner)          # ← sub-class hook

        # ── Buttons ─────────────────────────────────────────────────────────
        btn_row = tk.Frame(self, bg=BG)
        btn_row.pack(pady=16, padx=28, fill="x")
        make_button(btn_row, "  Calculate  ", self._do_calculate).pack(side="left")
        tk.Frame(btn_row, bg=BG, width=12).pack(side="left")
        make_button(btn_row, "  Reset  ", self._do_reset,
                    bg="#3A3D5C").pack(side="left")

        # ── Result card ─────────────────────────────────────────────────────
        res_card = make_card(self)
        res_card.pack(fill="x", padx=28, pady=(0, 24))

        tk.Label(res_card, text="Results", font=FONT_HEAD,
                 fg=TEXT, bg=PANEL).pack(anchor="w", padx=16, pady=(12, 4))
        make_separator(res_card).pack(fill="x", padx=16, pady=(0, 8))

        self._result_frame = tk.Frame(res_card, bg=PANEL)
        self._result_frame.pack(fill="x", padx=16, pady=(0, 16))

        self._error_var = tk.StringVar()
        self._error_lbl = tk.Label(
            self._result_frame, textvariable=self._error_var,
            font=FONT_LABEL, fg=ERROR, bg=PANEL,
            wraplength=420, justify="left",
        )

        self._note_var = tk.StringVar()
        self._note_lbl = tk.Label(
            self._result_frame, textvariable=self._note_var,
            font=FONT_NOTE, fg=TEXT_DIM, bg=PANEL,
            wraplength=420, justify="left",
        )

        self._placeholder_lbl = tk.Label(
            self._result_frame,
            text="Enter values above and press Calculate.",
            font=FONT_LABEL, fg=TEXT_DIM, bg=PANEL,
        )
        self._placeholder_lbl.pack(pady=8)

    # ── Helpers for sub-classes ───────────────────────────────────────────────

    def _clear_results(self):
        for w in self._result_frame.winfo_children():
            w.pack_forget()
        self._error_var.set("")
        self._note_var.set("")
        self._placeholder_lbl.pack(pady=8)

    def _show_error(self, message: str):
        for w in self._result_frame.winfo_children():
            w.pack_forget()
        self._error_var.set(f"⚠  {message}")
        self._error_lbl.pack(anchor="w", pady=6)

    def _show_results(self, rows: list[tuple[str, str]], note: str = ""):
        """
        Display result rows.
        rows: list of (label, value) tuples
        """
        for w in self._result_frame.winfo_children():
            w.pack_forget()

        for label, value in rows:
            row_frame = tk.Frame(self._result_frame, bg=PANEL)
            row_frame.pack(fill="x", pady=3)
            tk.Label(row_frame, text=label, font=FONT_LABEL,
                     fg=TEXT_DIM, bg=PANEL, anchor="w",
                     width=28).pack(side="left")
            tk.Label(row_frame, text=value, font=FONT_RESULT,
                     fg=ACCENT2, bg=PANEL, anchor="w").pack(side="left")

        if note:
            make_separator(self._result_frame).pack(fill="x", pady=(8, 4))
            self._note_var.set(note)
            self._note_lbl.pack(anchor="w", pady=(0, 4))

    # ── Abstract stubs ────────────────────────────────────────────────────────

    def _build_inputs(self, container):
        raise NotImplementedError

    def _do_calculate(self):
        raise NotImplementedError

    def _do_reset(self):
        self._clear_results()
