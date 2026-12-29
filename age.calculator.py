import platform
import struct
import threading
import tkinter as tk
import winsound  # Windows built-in; ignored on macOS/Linux below
import pygame
from tkinter import messagebox 

class AgeSimulatorApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        pygame.mixer.init()
        self._beep_stop = threading.Event()
        self.root.title("Age Calculator")
        self.root.geometry("640x420")
        self.root.configure(bg="#0e1118")
        self.root.resizable(False, False)
        self.input_frame = tk.Frame(root, bg="#0e1118")
        self.result_frame = tk.Frame(root, bg="#0e1118")

        self._build_input_screen()
        self._build_result_screen()
        self._build_loading_screen()
        self.input_frame.pack(fill="both", expand=True, padx=36, pady=32)

    def _build_input_screen(self) -> None:
        title = tk.Label(
            self.input_frame,
            text="Age Calculator",
            font=("Helvetica", 28, "bold"),
            fg="#e8eef8",
            bg="#0e1118",
        )
        title.pack(pady=(8, 24))
        self.title_clicks = 0
        title.bind("<Button-1>", self.click_title)
        tk.Label(
            self.input_frame,
            text="Name",
            font=("Helvetica", 12),
            fg="#9fb0c8",
            bg="#0e1118",
        ).pack(anchor="w")

        self.name_entry = tk.Entry(
            self.input_frame,
            font=("Helvetica", 14),
            bg="#182030",
            fg="#ffffff",
            insertbackground="#ffffff",
            relief="flat",
        )
        self.name_entry.pack(fill="x", ipady=8, pady=(4, 16))

        tk.Label(
            self.input_frame,
            text="Age",
            font=("Helvetica", 12),
            fg="#9fb0c8",
            bg="#0e1118",
        ).pack(anchor="w")

        self.age_entry = tk.Entry(
            self.input_frame,
            font=("Helvetica", 14),
            bg="#182030",
            fg="#ffffff",
            insertbackground="#ffffff",
            relief="flat",
        )
        self.age_entry.pack(fill="x", ipady=8, pady=(4, 24))

        self.error_label = tk.Label(
            self.input_frame,
            text="",
            font=("", 11),
            fg="#ff6b6b",
            bg="#0e1118",
        )
        self.error_label.pack(pady=(0, 10))

        enter_btn = tk.Button(
            self.input_frame,
            text="Enter",
            font=("Helvetica", 14, "bold"),
            bg="#3b82f6",
            fg="#ffffff",
            activebackground="#2563eb",
            activeforeground="#ffffff",
            relief="flat",
            cursor="hand2",
            command=self.show_result,
        )
        enter_btn.pack(fill="x", ipady=0, pady=(0, 16))

        self.name_entry.bind("<Return>", lambda _e: self.age_entry.focus_set())
        self.age_entry.bind("<Return>", lambda _e: self.show_result())
        credit_btn = tk.Button(
            self.input_frame,
            text="Learn More About This App.",
            font=("Helvetica", 8),
            bg="#0e1118",
            fg="#657080",
            activebackground="#0e1118",
            activeforeground="#ffffff",
            relief="flat",
            cursor="hand2",
            command=self.show_creator,
        )
        credit_btn.place(relx=1.0, rely=1.0, anchor="se", x=0, y=5)

    def _build_result_screen(self) -> None:
        self.meta_label = tk.Label(
            self.result_frame,
            text="",
            font=("Helvetica", 14),
            fg="#9fb0c8",
            bg="#0e1118",
        )
        self.meta_label.pack(pady=(48, 12))

        self.big_label = tk.Label(
            self.result_frame,
            text="System Breach Detected.",
            font=("Calibri", 42, "bold"),
            fg="#ff0000",
            bg="#0e1118",
        )
        self.big_label.pack(expand=True)
        ip_label = tk.Label(
            self.result_frame,
            text="IP: 192.168.1.1",
            font=("Helvetica", 16),
            fg="#657080",
            bg="#0e1118",
        )
        ip_label.place(in_=self.big_label, relx=0.5, rely=1.0, anchor="n")
        back_btn = tk.Button(
            self.result_frame,
            text="Back",
            font=("helvetica", 12, "bold"),
            bg="#1e293b",
            fg="#e2e8f0",
            activebackground="#501C55",
            activeforeground="#ff0000",
            relief="flat",
            cursor="hand2",
            command=self.show_input,
        )
        back_btn.pack(pady=(0, 32), ipadx=24, ipady=8)
        

    def _build_loading_screen(self) -> None:
        self.loading_frame = tk.Frame(self.root, bg="#0e1118")
        self.loading_label = tk.Label(
            self.loading_frame,
            text="",
            font=("Helvetica", 16),
            fg="#e8eef8",
            bg="#0e1118",
        )
        self.loading_label.pack(pady=(150, 16))

        self.bar = tk.Canvas(
            self.loading_frame,
            width=400,
            height=18,
            bg="#182030",
            highlightthickness=0,
        )
        self.bar.pack()
        self.bar_fill = self.bar.create_rectangle(0, 0, 0, 18, fill="#3b82f6", width=0)

    def update_loading(self, percent: int) -> None:
        self.loading_label.config(text=f"Stealing your data... {percent}%")
        self.bar.coords(self.bar_fill, 0, 0, 4 * percent, 18)
        if percent < 99:
            # about 1 seconds to reach 99%
            self.root.after(60, self.update_loading, min(percent + 3, 99))
        else:
            # stall at 99% before the breach appears
            self.root.after(1200, self.show_breach)

    def show_breach(self) -> None:
        self.loading_frame.pack_forget()
        self.result_frame.pack(fill="both", expand=True)
        self.play_laugh()

    def click_title(self, _event) -> None:
        self.title_clicks += 1
        if self.title_clicks == 5:
            self.title_clicks = 0  # so it works again
            messagebox.showinfo("Secret", "You found the secret! Anonymous is watching.")

    def play_laugh(self) -> None:
        self._beep_stop.set()
        stop_event = threading.Event()
        self._beep_stop = stop_event

        def _worker() -> None:
            system = platform.system()
            # Descending "ha-ha-ha-ha" beeps on Windows
            if system == "Windows":
                notes = [(339, 339), (339, 339), (339, 339), (339, 339), (339, 339)]
                while not stop_event.is_set():
                    for freq, ms in notes:
                        if stop_event.is_set():
                            break
                        try:
                            winsound.Beep(freq, ms)
                        except RuntimeError:
                            return
                return

            while not stop_event.is_set():
                print("\a", flush=True)
                stop_event.wait(0.5)

        threading.Thread(target=_worker, daemon=True).start()

    def show_result(self) -> None:
        name = self.name_entry.get().strip()
        age = self.age_entry.get().strip()
        if name in ("Anonymous", "ANONYMOUS", "anonymous"):
            self.error_label.config(text="You cant mess with Anonymous,he will find you...")
            return
        if name in ("Elliot", 'elliot', "ELLIOT"):
            self.error_label.config(text="fsociety00")
            return
        if name in ("a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v","w", "x", "y", "z"):
            self.error_label.config(text="Be serious.")
            return
        if not name or not age:
            self.error_label.config(text="Fill out both fields.")  
            return
        if not age.isdecimal():
            self.error_label.config(text="Enter a valid number.")
            return
        if int(age) > 100:
            self.error_label.config(text="Are you a Vampire???")
            return 
        if int(age) <= 10:
            self.error_label.config(text="Get an Adult to hack for you.")
            return



        self.error_label.config(text="")
        self.meta_label.config(text=f"{name} — {age}")
        self.input_frame.pack_forget()
        self.root.focus_set()  # so pressing Enter again doesn't restart the bar
        self.loading_frame.pack(fill="both", expand=True)
        self.update_loading(0)

    def show_input(self) -> None:
        self._beep_stop.set()
        self.result_frame.pack_forget()
        self.input_frame.pack(fill="both", expand=True, padx=36, pady=32)
        self.name_entry.focus_set()
      
    def show_creator(self) -> None:
        messagebox.showinfo(
            "Creator",
            "I was created using Python by ANONYMOUS, a talented Hacker-i mean developer!  fsociety00"
        )


if __name__ == "__main__":
    root = tk.Tk()
    AgeSimulatorApp(root)
    root.mainloop()