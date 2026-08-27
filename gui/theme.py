"""
GUI helpers and shared theme constants for PCB Helper.
"""
import tkinter as tk
from tkinter import ttk

# ── Colour palette ────────────────────────────────────────────────────────────
BG          = "#1A1D2E"          # main background (deep navy)
PANEL       = "#242740"          # card / panel background
ACCENT      = "#4F8EF7"          # primary accent (blue)
ACCENT2     = "#6CEFB8"          # secondary accent (teal-green)
TEXT        = "#E8EAF6"          # primary text
TEXT_DIM    = "#8B90B8"          # muted label text
ERROR       = "#FF6B6B"          # error messages
SUCCESS     = "#6CEFB8"          # success / result colour
BORDER      = "#353858"          # subtle border
ENTRY_BG    = "#2C3057"          # entry widget background
BUTTON_BG   = "#4F8EF7"
BUTTON_FG   = "#FFFFFF"
BUTTON_HOV  = "#3A6FCC"

# ── Fonts ─────────────────────────────────────────────────────────────────────
FONT_TITLE  = ("Segoe UI", 18, "bold")
FONT_HEAD   = ("Segoe UI", 13, "bold")
FONT_LABEL  = ("Segoe UI", 10)
FONT_ENTRY  = ("Segoe UI", 11)
FONT_RESULT = ("Segoe UI", 11, "bold")
FONT_NOTE   = ("Segoe UI", 9, "italic")
FONT_BTN    = ("Segoe UI", 10, "bold")
FONT_SMALL  = ("Segoe UI", 9)


# ── Shared widget builders ─────────────────────────────────────────────────────

def apply_root_style(root: tk.Tk | tk.Toplevel) -> None:
    """Apply dark theme background to a top-level window."""
    root.configure(bg=BG)


def make_label(parent, text, font=FONT_LABEL, fg=TEXT_DIM, **kwargs):
    lbl = tk.Label(parent, text=text, font=font, fg=fg,
                   bg=parent.cget("bg") if hasattr(parent, "cget") else BG,
                   **kwargs)
    return lbl


def make_entry(parent, textvariable=None, width=20, **kwargs):
    entry = tk.Entry(
        parent,
        textvariable=textvariable,
        width=width,
        font=FONT_ENTRY,
        bg=ENTRY_BG,
        fg=TEXT,
        insertbackground=TEXT,
        relief="flat",
        bd=6,
        **kwargs,
    )
    return entry


def make_button(parent, text, command, bg=BUTTON_BG, fg=BUTTON_FG, **kwargs):
    btn = tk.Button(
        parent,
        text=text,
        command=command,
        font=FONT_BTN,
        bg=bg,
        fg=fg,
        activebackground=BUTTON_HOV,
        activeforeground=BUTTON_FG,
        relief="flat",
        cursor="hand2",
        padx=18,
        pady=8,
        bd=0,
        **kwargs,
    )
    # Hover effect
    btn.bind("<Enter>", lambda e: btn.config(bg=BUTTON_HOV))
    btn.bind("<Leave>", lambda e: btn.config(bg=bg))
    return btn


def make_separator(parent):
    sep = tk.Frame(parent, bg=BORDER, height=1)
    return sep


def make_card(parent, **kwargs):
    """Return a framed panel with rounded-look padding."""
    card = tk.Frame(parent, bg=PANEL, bd=0, relief="flat",
                    highlightbackground=BORDER, highlightthickness=1,
                    **kwargs)
    return card


def labeled_entry(parent, row, label_text, unit_text="", var=None):
    """
    Place a label + entry + unit label in a 3-column grid row.
    Returns the Entry widget.
    """
    tk.Label(parent, text=label_text, font=FONT_LABEL,
             fg=TEXT_DIM, bg=parent.cget("bg"),
             anchor="w").grid(row=row, column=0, sticky="w",
                              padx=(0, 8), pady=5)
    ent = make_entry(parent, textvariable=var, width=16)
    ent.grid(row=row, column=1, sticky="ew", pady=5)
    tk.Label(parent, text=unit_text, font=FONT_SMALL,
             fg=TEXT_DIM, bg=parent.cget("bg"),
             anchor="w").grid(row=row, column=2, sticky="w", padx=(6, 0))
    return ent


# ── Logo & Icon Helpers ───────────────────────────────────────────────────────
import os

_ASSETS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "assets")
_PHOTO_CACHE: dict[str, tk.PhotoImage] = {}


def get_logo_photo(filename: str = "logo_icon_64.png") -> tk.PhotoImage | None:
    """Retrieve or load a PhotoImage from pcb_helper/assets."""
    if filename not in _PHOTO_CACHE:
        path = os.path.join(_ASSETS_DIR, filename)
        if os.path.exists(path):
            try:
                _PHOTO_CACHE[filename] = tk.PhotoImage(file=path)
            except Exception:
                return None
        else:
            return None
    return _PHOTO_CACHE.get(filename)


def set_window_icon(window: tk.Tk | tk.Toplevel) -> None:
    """Set the window icon (titlebar and taskbar) to the PCB Helper logo."""
    try:
        ico_path = os.path.join(_ASSETS_DIR, "logo.ico")
        if os.path.exists(ico_path) and hasattr(window, "iconbitmap"):
            try:
                window.iconbitmap(ico_path)
            except Exception:
                pass
        photo = get_logo_photo("logo_icon_64.png")
        if photo and hasattr(window, "iconphoto"):
            window.iconphoto(True, photo)
    except Exception:
        pass

