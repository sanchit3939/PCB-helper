"""
PCB Helper — Main Entry Point

Run the application:
    python run.py
"""
import sys
import os

# Add parent directory to sys.path so pcb_helper can be loaded as a package
pkg_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(pkg_dir)

if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

from pcb_helper.main_menu import MainMenu


def main():
    app = MainMenu()
    app.mainloop()


if __name__ == "__main__":
    main()
