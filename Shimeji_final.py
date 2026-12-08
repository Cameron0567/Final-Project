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
        self.is_dragging = False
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
            'swim_right' : [
                tk.PhotoImage(file= 'swim_right.gif', format=f'gif -index {i}')
                for i in range(4)
            ],
            'swim_left' : [
                tk.PhotoImage(file= 'swim_left.gif', format=f'gif -index {i}')
                for i in range(4)
            ],
             'swim_right_up' : [
                tk.PhotoImage(file= 'swim_right_up.gif', format=f'gif -index {i}')
                for i in range(4)
            ],
            'swim_left_up' : [
                tk.PhotoImage(file= 'swim_left_up.gif', format=f'gif -index {i}')
                for i in range(4)
            ],
             'swim_right_down' : [
                tk.PhotoImage(file= 'swim_right_down.gif', format=f'gif -index {i}')
                for i in range(4)
            ],
             'swim_left_down' : [
                tk.PhotoImage(file= 'swim_left_down.gif', format=f'gif -index {i}')
                for i in range(4)
            ],
             'cheer_right' : [
                tk.PhotoImage(file= 'cheer_right.gif', format=f'gif -index {i}')
                for i in range(4)
            ],  
             'cheer_left' : [
                tk.PhotoImage(file= 'cheer_left.gif', format=f'gif -index {i}')
                for i in range(4)
            ],                                  
        }

        self.width = self.animations['swim_right'][0].width()
        self.height = self.animations['swim_right'][0].height()

        self.idle_sp = tk.PhotoImage(file= 'shark_idle_right.gif')
        self.cheer_sp = tk.PhotoImage(file= 'cheer_right.gif')
        self.clicked = False

        label = tk.Label(self.window, image=self.idle_sp, bg="white", bd=0)
        label.pack()

        self.x = 500
        self.y = self.window.winfo_screenheight() - self.height - 50
        self.floor_y = self.window.winfo_screenheight() - self.height

        self.window.geometry(f"{self.width}x{self.height}+{self.x}+{self.y}")


        self.label.bind('<B1-Motion>', self.drag)
        self.label.bind('<Button-3>', lambda e: self.window.destroy())
        self.label.bind('<ButtonPress-1>', self.pickup)
        self.label.bind('<ButtonRelease-1>', self.drop)
        self.label.bind('<Button-1>', self.click)
        self.reset_timer = None
        self.update()
        self.window.mainloop()

    def pickup(self, event):
        self.is_dragging = True
        self.frame_index = 0
        self.x = event.x_root
        self.y = event.y_root
        self.vy = 0
        self.state = 'pickup'

    def drag(self, event):
        self.x = event.x_root - 50
        self.y = event.y_root - 50
        self.state = 'pickup'

    def drop(self, event):
        if self.is_dragging:
            self.is_dragging = False
            self.frame_index = 0
            self.state = 'idle'

    def click(self, event):
        self.frame_index = 0
        self.state = (
            'cheer_left'
            if 'left' in self.state or self.state == 'idle'
            else 'cheer_right'
         )
        if self.reset_timer is not None:
            self.window.after_cancel(self.reset_timer)
        self.reset_timer = self.window.after(1000, self.reset_sp)


    def reset_sp(self):
            self.label.config(image=self.idle_sp)
            self.reset_timer = None
       
    def update(self):
        frames = self.animations[self.state]
        self.frame_index = (self.frame_index + 1) % len(frames)
        self.label.configure(image=frames[self.frame_index])


        if self.state == 'walk_right':
            self.x += 5
        elif self.state == 'walk_left':
            self.x -= 5
        elif self.state == 'swim_right':
            self.x -= 5
        elif self.state == 'swim_left':
            self.x += 5
        elif self.state == 'swim_right_up':
            self.y += 5
        elif self.state == 'swim_left_up':
            self.y += 5
        elif self.state == 'swim_right_down':
            self.y -= 5
        elif self.state == 'swim_left_down':
            self.y -= 5

        screen_width = self.window.winfo_screenwidth()
        screen_height  = self.window.winfo_screenheight()

        if self.x < 0:
            self.x = 0
            self.state = 'walk_right'
        elif self.x > screen_width - self.width:
            self.x = screen_width - self.width
            self.state = 'walk_left'

        if self.y < 0:
            self.y = 0
            self.state = 'swim_right_up'
        elif self.y > screen_height - self.height:
            self.y = screen_height - self.height
            self.state = 'swim_right_down'

        if self.frame_index == 0 and random.random() < 0.3:
            self.state = random.choice(['idle','idle_2','walk_right','walk_left','swim_right','swim_left'])
        

        self.window.geometry(f'{self.width}x{self.height}+{int(self.x)}+{int(self.y)}')
        self.window.after(100, self.update)

if __name__ == '__main__':
    Shimeji()

