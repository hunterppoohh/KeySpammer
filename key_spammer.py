import tkinter as tk
from threading import Thread, Event
import time
import random
from pynput.keyboard import Controller

keyboard = Controller()

class KeyPresser(Thread):
    def __init__(self, stop_event, key_func):
        super().__init__()
        self.stop_event = stop_event
        self.key_func = key_func

    def run(self):
        while not self.stop_event.is_set():
            key = self.key_func()
            if key:
                keyboard.press(key)
                keyboard.release(key)
            time.sleep(random.uniform(0.3, 0.6))  # random delay

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Key Spammer")

        # Dark mode colors
        self.bg_color = "#2e2e2e"
        self.fg_color = "#ffffff"
        self.button_color = "#444444"

        # Make the window bigger
        self.root.geometry("300x200")
        self.center_window()
        self.root.configure(bg=self.bg_color)

        self.status_label = tk.Label(root, text="Stopped", font=("Arial", 16), fg="red", bg=self.bg_color)
        self.status_label.pack(pady=10)

        self.key_label = tk.Label(root, text="Key to spam:", fg=self.fg_color, bg=self.bg_color)
        self.key_label.pack()

        self.key_entry = tk.Entry(root, width=10, justify="center", bg="#555555", fg="#ffffff", insertbackground="#ffffff")
        self.key_entry.insert(0, "9")  # default key
        self.key_entry.pack(pady=5)

        self.toggle_btn = tk.Button(root, text="Start", command=self.toggle, bg=self.button_color, fg=self.fg_color, activebackground="#666666", activeforeground=self.fg_color)
        self.toggle_btn.pack(pady=10)

        self.running = False
        self.stop_event = Event()
        self.thread = None

    def center_window(self):
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')

    def get_key(self):
        return self.key_entry.get().strip()

    def toggle(self):
        if not self.running:
            self.root.focus()  # remove focus from entry box
            self.stop_event.clear()
            self.thread = KeyPresser(self.stop_event, self.get_key)
            self.thread.start()
            self.status_label.config(text="Running", fg="green")
            self.toggle_btn.config(text="Stop")
            self.running = True
        else:
            self.stop_event.set()
            self.thread.join()
            self.status_label.config(text="Stopped", fg="red")
            self.toggle_btn.config(text="Start")
            self.running = False

if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()
