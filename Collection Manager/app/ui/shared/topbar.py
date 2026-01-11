import tkinter as tk
from app.ui.forms.add import AddForm


class Topbar(tk.Frame):
    def __init__(self, master, callbacks: dict):
        super().__init__(master, bg="#2D2D2D", height=50)

        for label, callback in callbacks.items():
            b = tk.Button(self,
                          text=label.capitalize(),
                          command=callback,
                          bg="#404040",
                          fg="#FFFFFF",
                          padx=15,
                          pady=5,
                          relief="flat")
            b.pack(side="left", padx=5, pady=5)

        tk.Label(self, bg="#2D2D2D").pack(
            side="left", expand=True, fill="both")
