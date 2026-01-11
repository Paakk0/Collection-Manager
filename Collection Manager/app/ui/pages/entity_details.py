import tkinter as tk
from PIL import Image, ImageTk
from app.services.entity_service import EntityService
from app.database.models.entities import Entity


class EntityDetails(tk.Frame):
    def __init__(self, master):
        super().__init__(master, bg="#1A1A1A")
        self.entity_service = EntityService()
        self.extra_images = []
        self.current_image = None
        self.build()

    def build(self):
        self.pack(side="right", fill="both", expand=True)

        self.image_container = tk.Frame(self, bg="#1A1A1A")
        self.image_container.pack(pady=20)

        self.image_label = tk.Label(self.image_container,
                                    bg="#1A1A1A",
                                    width=220,
                                    height=220,
                                    relief="flat")
        self.image_label.pack()

        self.details_frame = tk.Frame(self, bg="#242424", padx=15, pady=15)
        self.details_frame.pack(fill="x", padx=20, pady=15)

        title = tk.Label(self.details_frame,
                         text="Details",
                         bg="#242424",
                         fg="white",
                         font=("Segoe UI", 14, "bold"))
        title.pack(anchor="w", pady=(0, 10))

        self.info_frame = tk.Frame(self.details_frame, bg="#242424")
        self.info_frame.pack(fill="x")

        images_container = tk.Frame(self, bg="#1A1A1A")
        images_container.pack(fill="x", padx=10, pady=10)

        canvas = tk.Canvas(images_container,
                           height=100,
                           bg="#1A1A1A",
                           highlightthickness=0)
        canvas.pack(side="left", fill="x", expand=True)

        scrollbar = tk.Scrollbar(images_container,
                                 orient="horizontal",
                                 command=canvas.xview)
        scrollbar.pack(side="bottom", fill="x")

        canvas.configure(xscrollcommand=scrollbar.set)

        self.extra_images_frame = tk.Frame(canvas, bg="#1A1A1A")
        self.extra_images_window = canvas.create_window(
            (0, 0), window=self.extra_images_frame, anchor="nw")

        self.extra_images_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

    def set_main_image(self, path):
        try:
            img = Image.open(path)
            img.thumbnail((250, 250))
            self.current_image = ImageTk.PhotoImage(img)
            self.image_label.config(image=self.current_image, text="")
        except Exception:
            self.image_label.config(text="No image", fg="white")

    def add_thumbnail(self, path):
        try:
            img = Image.open(path)
            img.thumbnail((100, 100))
            image = ImageTk.PhotoImage(img)
            self.extra_images.append(image)

            lbl = tk.Label(self.extra_images_frame,
                           image=image,
                           bg="#2E2E2E",
                           relief="flat",
                           padx=4,
                           pady=4)
            lbl.pack(side="left", padx=6)
            lbl.bind("<Button-1>", lambda e, p=path: self.set_main_image(p))

        except Exception as e:
            print("Thumbnail error:", e)

    def update_details(self, entity: Entity):
        for w in self.info_frame.winfo_children():
            w.destroy()

        for w in self.extra_images_frame.winfo_children():
            w.destroy()

        self.extra_images.clear()

        self.set_main_image(self.entity_service.get_default_image(entity))

        data = entity.to_dict()
        for key, value in data.items():
            if key == "images":
                continue

            tk.Label(self.info_frame,
                     text=f"{key.capitalize()}: {value}",
                     anchor="w",
                     bg="#242424",
                     fg="white",
                     font=("Segoe UI", 10),
                     pady=2).pack(fill="x")

        for img_path in entity.images:
            self.add_thumbnail(img_path)
