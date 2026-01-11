import tkinter as tk
from app.services.category_service import CategoryService


class Sidebar(tk.Frame):
    def __init__(self, master, select_callback=None):
        super().__init__(master, bg="#2D2D2D", width=120)
        self.select_callback = select_callback

        tk.Label(self, text="Categories", bg="#3D3D3D", fg="#FFFFFF")\
            .pack(side="top", pady=10, fill="y")

        self.category_service = CategoryService()
        self.categories = self.category_service.get_all_categories()

        for category in self.categories:
            b = tk.Button(self,
                          text=category,
                          command=lambda c=category: self.on_select(c),
                          bg="#444",
                          fg="white",
                          padx=15,
                          pady=5,
                          relief="flat")
            b.pack(side="top", padx=5, pady=5)

    def on_select(self, category):
        if self.select_callback:
            self.select_callback(category)
