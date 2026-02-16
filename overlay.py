import tkinter as tk
from tkinter import Canvas
from PIL import Image, ImageTk, ImageGrab
import ctypes
import platform
from color_utils import get_colour_name

# Enable DPI awareness on Windows to ensure correct screen coordinates
if platform.system() == "Windows":
    try:
        ctypes.windll.shcore.SetProcessDpiAwareness(1)
    except Exception:
        ctypes.windll.user32.SetProcessDPIAware()

class ColorPickerOverlay:
    def __init__(self, on_pick_callback, root=None):
        if root:
            self.root = tk.Toplevel(root)
            self.is_toplevel = True
        else:
            self.root = tk.Tk()
            self.is_toplevel = False

        self.root.attributes('-fullscreen', True)
        self.root.attributes('-topmost', True)
        self.root.attributes('-alpha', 1.0)

        # Hide the mouse cursor
        self.root.config(cursor="crosshair")

        self.on_pick_callback = on_pick_callback

        # Capture screen
        self.screen_image = ImageGrab.grab(all_screens=True)
        self.photo_image = ImageTk.PhotoImage(self.screen_image)

        self.canvas = Canvas(self.root, highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        self.canvas.create_image(0, 0, image=self.photo_image, anchor="nw")

        # Tooltip elements
        self.tooltip_rect = self.canvas.create_rectangle(0, 0, 0, 0, fill="white", outline="black")
        # Use Microsoft YaHei for better Chinese support
        self.tooltip_text = self.canvas.create_text(0, 0, text="", anchor="nw", font=("Microsoft YaHei", 10))

        # Bind events
        self.root.bind('<Motion>', self.on_mouse_move)
        self.root.bind('<Button-1>', self.on_click)
        self.root.bind('<Escape>', self.close)

        # Bring to front forcefully
        self.root.lift()
        self.root.focus_force()

    def start(self):
        if not self.is_toplevel:
            self.root.mainloop()
        else:
            # For Toplevel, just wait for window to be destroyed if blocking is needed,
            # or rely on main loop.
            pass

    def close(self, event=None):
        self.root.destroy()

    def on_mouse_move(self, event):
        x, y = event.x, event.y

        # Get pixel color from the original image
        # Note: Handling multi-monitor coordinates might be tricky with Pillow depending on setup.
        # Assuming single monitor or simple extended desktop for now.
        try:
            # Check bounds
            if 0 <= x < self.screen_image.width and 0 <= y < self.screen_image.height:
                rgb = self.screen_image.getpixel((x, y))
                self.update_tooltip(x, y, rgb)
        except Exception as e:
            print(f"Error getting pixel: {e}")

    def update_tooltip(self, x, y, rgb):
        r, g, b = rgb
        hex_val = f"#{r:02x}{g:02x}{b:02x}"
        try:
            name = get_colour_name(rgb)
        except Exception:
            name = "Unknown"

        text = f"名称: {name}\nRGB: {rgb}\nHEX: {hex_val}"
        # Update text
        self.canvas.itemconfig(self.tooltip_text, text=text)

        # Measure text size
        bbox = self.canvas.bbox(self.tooltip_text)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]

        # Position tooltip near cursor but not under it
        offset_x = 20
        offset_y = 20

        # Ensure tooltip stays on screen
        tooltip_x = x + offset_x
        tooltip_y = y + offset_y

        if tooltip_x + text_width > self.root.winfo_width():
            tooltip_x = x - text_width - offset_x

        if tooltip_y + text_height > self.root.winfo_height():
            tooltip_y = y - text_height - offset_y

        self.canvas.coords(self.tooltip_text, tooltip_x + 5, tooltip_y + 5)
        self.canvas.coords(self.tooltip_rect, tooltip_x, tooltip_y, tooltip_x + text_width + 10, tooltip_y + text_height + 10)

        # Lift tooltip elements
        self.canvas.tag_raise(self.tooltip_rect)
        self.canvas.tag_raise(self.tooltip_text)

    def on_click(self, event):
        x, y = event.x, event.y
        if 0 <= x < self.screen_image.width and 0 <= y < self.screen_image.height:
            rgb = self.screen_image.getpixel((x, y))
            self.on_pick_callback(rgb)
        self.close()

if __name__ == "__main__":
    def dummy_callback(rgb):
        print(f"Picked: {rgb}")

    overlay = ColorPickerOverlay(dummy_callback)
    overlay.start()
