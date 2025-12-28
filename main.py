# Project by Tarrush Saxena
import sys
import os

# Add src to python path to specific modules
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.gui.drowsiness_gui import DrowsinessApp
import tkinter as tk

def main():
    root = tk.Tk()
    app = DrowsinessApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
