
import tkinter as tk
from tkinter import colorchooser

class SketchBookApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Paint")
        # Canvas settings
        self.canvas = tk.Canvas(root, bg='white', width=800, height=600)
        self.canvas.pack(fill=tk.BOTH, expand=True)

        # Default drawing settings
        self.current_color = 'black'
        self.line_width = 2
        self.tool = 'Pen'
        self.mode = 'Pencil'
        self.previous_x = None
        self.previous_y = None
        self.shapes = []
        self.shape_size = 50

        # Create toolbar
        self.create_toolbar()

        # Bind mouse events
        self.canvas.bind("<Button-1>", self.on_click)
        self.canvas.bind("<B1-Motion>", self.on_drag)
        self.canvas.bind("<ButtonRelease-1>", self.on_release)

    def create_toolbar(self):
        """Creates the toolbar for drawing controls."""
        toolbar = tk.Frame(self.root, pady=10)
        toolbar.pack(side=tk.TOP, fill=tk.X)

        button_options = {'font': ('Arial', 10), 'width': 8, 'height': 1}
        dropdown_options = {'font': ('Arial', 10), 'width': 4}

        # Drawing mode buttons
        tk.Button(toolbar, text='Pencil', command=lambda: self.set_mode('Pencil'), **button_options).pack(side=tk.LEFT, padx=5)
        tk.Button(toolbar, text='Circle', command=lambda: self.set_mode('Circle'), **button_options).pack(side=tk.LEFT, padx=5)
        tk.Button(toolbar, text='Square', command=lambda: self.set_mode('Square'), **button_options).pack(side=tk.LEFT, padx=5)
        tk.Button(toolbar, text='Triangle', command=lambda: self.set_mode('Triangle'), **button_options).pack(side=tk.LEFT, padx=5)
        tk.Button(toolbar, text='Rectangle', command=lambda: self.set_mode('Rectangle'), **button_options).pack(side=tk.LEFT, padx=5)
        tk.Button(toolbar, text='Eraser', command=lambda: self.set_mode('Eraser'), **button_options).pack(side=tk.LEFT, padx=5)
        tk.Button(toolbar, text='Fill', command=lambda: self.set_mode('Fill'), **button_options).pack(side=tk.LEFT, padx=5)

        # Tool selection buttons
        tk.Button(toolbar, text='Pen', command=lambda: self.set_tool('Pen'), **button_options).pack(side=tk.LEFT, padx=5)
        tk.Button(toolbar, text='Brush', command=lambda: self.set_tool('Brush'), **button_options).pack(side=tk.LEFT, padx=5)

        # Color picker
        tk.Button(toolbar, text='Color', command=self.choose_color, **button_options).pack(side=tk.LEFT, padx=5)
        tk.Button(toolbar, text='Clear', command=self.clear_canvas, **button_options).pack(side=tk.LEFT, padx=5)

        # Brush size dropdown
        tk.Label(toolbar, text='Brush Size:', font=('Arial', 10)).pack(side=tk.LEFT, padx=5)
        self.line_width_var = tk.StringVar(value=str(self.line_width))
        line_width_options = [1, 2, 4, 6, 8, 10, 20, 35, 50]
        self.line_width_menu = tk.OptionMenu(toolbar, self.line_width_var, *line_width_options, command=self.set_line_width)
        self.line_width_menu.config(**dropdown_options)
        self.line_width_menu.pack(side=tk.LEFT, padx=5)

        # Shape size dropdown
        tk.Label(toolbar, text='Shape Size:', font=('Arial', 10)).pack(side=tk.LEFT, padx=5)
        self.shape_size_var = tk.StringVar(value=str(self.shape_size))
        shape_size_options = [10, 20, 30, 50, 75, 100, 250, 500]
        self.shape_size_menu = tk.OptionMenu(toolbar, self.shape_size_var, *shape_size_options, command=self.set_shape_size)
        self.shape_size_menu.config(**dropdown_options)
        self.shape_size_menu.pack(side=tk.LEFT, padx=5)

    def set_mode(self, mode):
        self.mode = mode

    def set_tool(self, tool):
        self.tool = tool
        self.line_width_var.set(str(self.line_width))

    def choose_color(self):
        color = colorchooser.askcolor()[1]
        if color:
            self.current_color = color

    def set_line_width(self, value):
        self.line_width = int(value)

    def set_shape_size(self, value):
        self.shape_size = int(value)

    def clear_canvas(self):
        self.canvas.delete("all")
        self.shapes.clear()

    def on_click(self, event):
        self.previous_x = event.x
        self.previous_y = event.y

        if self.mode == 'Circle':
            self.draw_circle(event.x, event.y)
        elif self.mode == 'Square':
            self.draw_square(event.x, event.y)
        elif self.mode == 'Triangle':
            self.draw_triangle(event.x, event.y)
        elif self.mode == 'Rectangle':
            self.draw_rectangle(event.x, event.y)
        elif self.mode == 'Eraser':
            self.erase(event.x, event.y)
        elif self.mode == 'Fill':
            self.fill_shape(event.x, event.y)

    def on_drag(self, event):
        """Handles mouse drag for drawing and erasing."""
        if self.mode == 'Pencil' and self.previous_x and self.previous_y:
            self.draw_line(event.x, event.y)
        elif self.mode == 'Eraser':
            self.erase(event.x, event.y)
        self.previous_x = event.x
        self.previous_y = event.y

    def on_release(self, event):
        self.previous_x = None
        self.previous_y = None

    def draw_line(self, x, y):
        self.canvas.create_line(self.previous_x, self.previous_y, x, y, fill=self.current_color, width=self.line_width, capstyle=tk.ROUND)

    def draw_circle(self, x, y):
        radius = self.shape_size / 2
        self.canvas.create_oval(x - radius, y - radius, x + radius, y + radius, outline=self.current_color, width=self.line_width)

    def draw_square(self, x, y):
        half_size = self.shape_size / 2
        self.canvas.create_rectangle(x - half_size, y - half_size, x + half_size, y + half_size, outline=self.current_color, width=self.line_width)

    def draw_triangle(self, x, y):
        half_size = self.shape_size / 2
        self.canvas.create_polygon(x, y - half_size, x - half_size, y + half_size, x + half_size, y + half_size,
                                   outline=self.current_color, width=self.line_width, fill='')

    def draw_rectangle(self, x, y):
        half_size = self.shape_size / 2
        self.canvas.create_rectangle(x - half_size, y - (half_size / 2), x + half_size, y + (half_size / 2), outline=self.current_color, width=self.line_width)

    def erase(self, x, y):
        items = self.canvas.find_overlapping(x - 10, y - 10, x + 10, y + 10)
        for item in items:
            self.canvas.delete(item)

    def fill_shape(self, x, y):
        selected = self.canvas.find_closest(x, y)
        if selected:
            self.canvas.itemconfig(selected[0], fill=self.current_color)


if __name__ == "__main__":
    root = tk.Tk()
    app = SketchBookApp(root)
    root.mainloop()