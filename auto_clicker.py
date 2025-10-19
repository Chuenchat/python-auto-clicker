import tkinter as tk
from tkinter import ttk
import pyautogui
import threading
import time
from pynput import keyboard

class AutoClicker:
    def __init__(self, root):
        self.root = root
        self.root.title("Auto Clicker")
        self.root.geometry("400x350")
        self.root.resizable(False, False)

        self.is_running = False
        self.click_thread = None
        self.listener = None

        # Default values
        self.click_interval = 1.0
        self.click_type = "left"
        self.click_mode = "single"

        self.setup_ui()
        self.setup_hotkeys()

    def setup_ui(self):
        # Title
        title_label = tk.Label(
            self.root,
            text="Python Auto Clicker",
            font=("Arial", 16, "bold")
        )
        title_label.pack(pady=10)

        # Click interval frame
        interval_frame = tk.LabelFrame(self.root, text="Click Interval", padx=20, pady=10)
        interval_frame.pack(pady=10, padx=20, fill="x")

        tk.Label(interval_frame, text="Hours:").grid(row=0, column=0, sticky="w")
        self.hours_var = tk.StringVar(value="0")
        hours_spin = tk.Spinbox(interval_frame, from_=0, to=23, textvariable=self.hours_var, width=10)
        hours_spin.grid(row=0, column=1, padx=5)

        tk.Label(interval_frame, text="Minutes:").grid(row=0, column=2, sticky="w", padx=(10, 0))
        self.minutes_var = tk.StringVar(value="0")
        minutes_spin = tk.Spinbox(interval_frame, from_=0, to=59, textvariable=self.minutes_var, width=10)
        minutes_spin.grid(row=0, column=3, padx=5)

        tk.Label(interval_frame, text="Seconds:").grid(row=1, column=0, sticky="w", pady=(5, 0))
        self.seconds_var = tk.StringVar(value="1")
        seconds_spin = tk.Spinbox(interval_frame, from_=0, to=59, textvariable=self.seconds_var, width=10)
        seconds_spin.grid(row=1, column=1, padx=5, pady=(5, 0))

        tk.Label(interval_frame, text="Milliseconds:").grid(row=1, column=2, sticky="w", padx=(10, 0), pady=(5, 0))
        self.milliseconds_var = tk.StringVar(value="0")
        milliseconds_spin = tk.Spinbox(interval_frame, from_=0, to=999, textvariable=self.milliseconds_var, width=10)
        milliseconds_spin.grid(row=1, column=3, padx=5, pady=(5, 0))

        # Click options frame
        options_frame = tk.LabelFrame(self.root, text="Click Options", padx=20, pady=10)
        options_frame.pack(pady=10, padx=20, fill="x")

        tk.Label(options_frame, text="Mouse Button:").grid(row=0, column=0, sticky="w")
        self.button_var = tk.StringVar(value="left")
        button_combo = ttk.Combobox(options_frame, textvariable=self.button_var,
                                    values=["left", "right", "middle"], state="readonly", width=15)
        button_combo.grid(row=0, column=1, padx=5)

        tk.Label(options_frame, text="Click Type:").grid(row=1, column=0, sticky="w", pady=(5, 0))
        self.type_var = tk.StringVar(value="single")
        type_combo = ttk.Combobox(options_frame, textvariable=self.type_var,
                                  values=["single", "double"], state="readonly", width=15)
        type_combo.grid(row=1, column=1, padx=5, pady=(5, 0))

        # Status label
        self.status_label = tk.Label(
            self.root,
            text="Status: Stopped",
            font=("Arial", 10),
            fg="red"
        )
        self.status_label.pack(pady=10)

        # Hotkey info
        hotkey_label = tk.Label(
            self.root,
            text="Press F6 to Start/Stop",
            font=("Arial", 9),
            fg="blue"
        )
        hotkey_label.pack(pady=5)

        # Start/Stop button
        self.toggle_button = tk.Button(
            self.root,
            text="Start (F6)",
            command=self.toggle_clicking,
            bg="#4CAF50",
            fg="white",
            font=("Arial", 12, "bold"),
            width=15,
            height=2
        )
        self.toggle_button.pack(pady=10)

    def setup_hotkeys(self):
        """Setup global hotkey listener"""
        def on_press(key):
            try:
                if key == keyboard.Key.f6:
                    self.toggle_clicking()
            except:
                pass

        self.listener = keyboard.Listener(on_press=on_press)
        self.listener.start()

    def calculate_interval(self):
        """Calculate total interval in seconds"""
        hours = int(self.hours_var.get() or 0)
        minutes = int(self.minutes_var.get() or 0)
        seconds = int(self.seconds_var.get() or 0)
        milliseconds = int(self.milliseconds_var.get() or 0)

        total_seconds = hours * 3600 + minutes * 60 + seconds + milliseconds / 1000
        return max(0.001, total_seconds)  # Minimum 1ms interval

    def click_loop(self):
        """Main clicking loop"""
        while self.is_running:
            try:
                button = self.button_var.get()
                clicks = 2 if self.type_var.get() == "double" else 1

                pyautogui.click(button=button, clicks=clicks)
                time.sleep(self.click_interval)
            except Exception as e:
                print(f"Error during clicking: {e}")
                break

    def toggle_clicking(self):
        """Start or stop the auto clicker"""
        if not self.is_running:
            self.start_clicking()
        else:
            self.stop_clicking()

    def start_clicking(self):
        """Start auto clicking"""
        self.is_running = True
        self.click_interval = self.calculate_interval()

        # Update UI
        self.status_label.config(text="Status: Running", fg="green")
        self.toggle_button.config(text="Stop (F6)", bg="#f44336")

        # Start clicking thread
        self.click_thread = threading.Thread(target=self.click_loop, daemon=True)
        self.click_thread.start()

    def stop_clicking(self):
        """Stop auto clicking"""
        self.is_running = False

        # Update UI
        self.status_label.config(text="Status: Stopped", fg="red")
        self.toggle_button.config(text="Start (F6)", bg="#4CAF50")

    def on_closing(self):
        """Clean up when closing the application"""
        self.stop_clicking()
        if self.listener:
            self.listener.stop()
        self.root.destroy()

def main():
    root = tk.Tk()
    app = AutoClicker(root)
    root.protocol("WM_DELETE_WINDOW", app.on_closing)
    root.mainloop()

if __name__ == "__main__":
    main()
