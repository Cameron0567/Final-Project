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
        self.state = 'idle'
        self.frame_index = 0

        self.animations = {
            'idle' : [
                tk.PhotoImage(file= 'shark_idle_left.gif', format=f'gif -index {i}')
                for i in range(4)
            ],
            'idle_2' : [
                tk.PhotoImage(file= 'shark_idle_right.gif', format=f'gif -index {i}')
                for i in range(4)
            ],
            'walk_right' : [
                tk.PhotoImage(file= 'shark_walk_right.gif', format=f'gif -index {i}')
                for i in range(4)
            ],
            'walk_left' : [
                tk.PhotoImage(file= 'shark_walk_left.gif', format= f'gif -index {i}')
                for i in range(4)
            ],
            'pickup' : [
                tk.PhotoImage(file= 'shark_pickup.gif', format=f'gif -index {i}')
                for i in range(4)
            ],
        }

        self.label.bind('<B1-Motion>', self.drag)
        self.label.bind('<Button-3>', lambda e: self.window.destroy())
        self.label.bind('<ButtonPress-1>', self.pickup)
        self.label.bind('<ButtonRelease-1>', self.drop)
        self.update()
        self.window.mainloop()

    def pickup(self, event):
        self.is_dragging = True
        self.frame_index = 0
        self.x = event.x_root
        self.y = event.y_root
        self.state = 'pickup'

    def drag(self, event):
        self.x = event.x_root - 50
        self.y = event.y_root - 50
        self.state = 'pickup'

    def drop(self, event):
        self.is_dragging = False
        self.frame_index = 0

    def update(self):
        frames = self.animations[self.state]
        self.frame_index = (self.frame_index + 1) % len(frames)
        self.label.configure(image=frames[self.frame_index])

        if self.state == 'walk_right':
            self.x += 5
        elif self.state == 'walk_left':
            self.x -= 5
        screen_width = self.window.winfo_screenwidth()
        if self.x < 0:
            self.x = 0
            self.state = 'walk_right'
        elif self.x > screen_width - 100:
            self.x = screen_width - 100
            self.state = 'walk_left'
        if self.frame_index == 0 and random.random() < 0.3:
            self.state = random.choice(['idle','idle_2','walk_right','walk_left'])

        self.window.geometry(f'100x100+{self.x}+{self.y}')
        self.window.after(100, self.update)

if __name__ == '__main__':
    Shimeji()

