import random
import tkinter as tk


class Shimeji:

    def __init__(self):
        self.window = tk.Tk()
        self.window.overrideredirect(True)
        self.window.attributes('-topmost', True)
        self.window.wm_attributes('-transparentcolor', 'green')

        self.label = tk.Label(self.window, bd=0, bg='green')