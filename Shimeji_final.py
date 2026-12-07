import random
import tkinter as tk


class Shimeji:

    def __init__(self):
        self.window = tk.Tk()
        self.window.overrideredirect(True)
        self.window.attributes('-topmost', True)
        self.window.wm_attributes('-transparentcolor', 'green')

        self.label = tk.Label(self.window, bd=0, bg='green')
        self.label.pack()

        self.x = 500
        self.y = self.window.winfo_screenheight() - 150
        self.state = 'idol'
        self.frame_index = 0

        self.animations = {
            'idle' : [
                tk.PhotoImage(file= 'shark_idle_left.gif', format=f'gif -index{i}')
                for i in range(4)
            ],
            'walk_right' : [
                tk.PhotoImage(file= 'shark_walk_right.gif', format=f'gif -index{i}')
                for i in range(4)
            ],
            'walk_left' : [
                tk.PhotoImage(file= 'shark_walk_left.gif', format= f'gif -index{i}')
                for i in range(4)
            ],
            'pickup' : [
                tk.PhotoImage(file= 'shark_pickup.gif', format=f'gif -index{i}')
                for i in range(4)
            ],
        }

        self.label.bind('<B1-Motion>', self.drag)
        self.label.bind('<Button-3>', lambda e: self.window.destroy())
        self.update()
        self.window.mainloop()

