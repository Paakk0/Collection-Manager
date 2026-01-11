import tkinter as tk
from PIL import Image, ImageTk
from app.database.models.entities import Entity
from app.services.entity_service import EntityService


class ContentGrid(tk.Frame):
    def __init__(self, master):
        super().__init__(master, bg="#1E1E1E")
        self.entity_service = EntityService()
        self.buttons = []
        self.build()

    def build(self):
        self.canvas = tk.Canvas(self, bg="#1E1E1E", highlightthickness=0)
        self.canvas.pack(side="left", fill="both", expand=True)

        scrollbar = tk.Scrollbar(self,
                                 orient="vertical",
                                 command=self.canvas.yview)
        scrollbar.pack(side="right", fill="y")

        self.canvas.configure(yscrollcommand=scrollbar.set)

        self.inner = tk.Frame(self.canvas, bg="#1E1E1E")
        self.canvas_window = self.canvas.create_window(
            (0, 0), window=self.inner, anchor="nw")

        self.inner.bind("<Configure>", lambda e: self.canvas.configure(
            scrollregion=self.canvas.bbox("all")))
        self.canvas.bind("<Configure>", lambda e: self.canvas.itemconfig(
            self.canvas_window, width=e.width))

    def display_entities(self, entities: list[Entity], category: str):
        for widget in self.inner.winfo_children():
            widget.destroy()

        self.buttons.clear()
        self.entities = entities
        self.category = category

        header = tk.Label(self.inner,
                          text=f"{'-'*15} {self.category}: {len(self.entities)} {'-'*15}",
                          bg="#1E1E1E",
                          fg="#FFFFFF")
        header.grid(row=0, column=0, columnspan=5, pady=(5, 10))

        columns = 5
        img_size = (100, 150)

        for i, entity in enumerate(entities):
            row = (i // columns) + 1
            col = i % columns

            frame = tk.Frame(self.inner, bg="#2A3A2A", relief="raised")
            frame.grid(row=row, column=col, sticky="nsew")

            try:
                img_path = self.entity_service.get_default_image(entity)
                img = Image.open(img_path)
                img.thumbnail(img_size)
                img = ImageTk.PhotoImage(img)
            except Exception:
                img = None

            btn = tk.Button(frame,
                            text=entity.title,
                            image=img,
                            compound="top",
                            width=img_size[0],
                            height=img_size[1],
                            bg="#303030",
                            fg="#FFFFFF",
                            wraplength=img_size[0],
                            command=lambda e=entity: self.master.show_details(e))

            btn.image = img
            btn.pack(fill="both")
            self.buttons.append(btn)

        for col in range(columns):
            self.inner.grid_columnconfigure(col, weight=1)
