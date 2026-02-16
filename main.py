import tkinter as tk
from pynput import keyboard
from overlay import ColorPickerOverlay
from color_utils import get_colour_name
import threading
import queue

class ColorPickerApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.withdraw()  # Hide the main window
        self.queue = queue.Queue()
        self.overlays = []

    def on_pick(self, rgb):
        name = get_colour_name(rgb)
        hex_val = "#{:02x}{:02x}{:02x}".format(*rgb)
        result = f"已选择颜色: RGB{rgb} - HEX: {hex_val} - 名称: {name}"
        print(result)

        # Copy to clipboard (optional but useful)
        self.root.clipboard_clear()
        self.root.clipboard_append(hex_val)
        self.root.update()

    def show_overlay(self):
        try:
            # We pass self.root so overlay creates a Toplevel
            app = ColorPickerOverlay(self.on_pick, root=self.root)
            app.start()
            self.overlays.append(app)
        except Exception as e:
            print(f"Error showing overlay: {e}")

    def on_activate(self):
        print('Global hotkey activated!')
        self.queue.put("SHOW_OVERLAY")

    def process_queue(self):
        try:
            while True:
                task = self.queue.get_nowait()
                if task == "SHOW_OVERLAY":
                    self.show_overlay()
        except queue.Empty:
            pass

        self.root.after(100, self.process_queue)

    def run(self):
        print("Color Picker running... Press F3 to pick a color.")

        # Setup global hotkey
        # Note: We need to keep a reference to stop it later if needed,
        # but for a daemon app, it's fine.
        with keyboard.GlobalHotKeys({'<f3>': self.on_activate}) as hotkey:
            # Start queue processing
            self.process_queue()
            self.root.mainloop()

if __name__ == '__main__':
    app = ColorPickerApp()
    app.run()

