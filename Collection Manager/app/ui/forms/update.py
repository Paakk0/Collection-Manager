import tkinter as tk
from tkinter import filedialog
from tkcalendar import DateEntry
from datetime import datetime

from app.services.entity_service import EntityService
from app.services.category_service import CategoryService
from app.database.models.entities import ENTITY_REGISTRY

from app.ui.forms.form_builder import *


class UpdateForm(tk.Toplevel):
    def __init__(self, master, category, entity):
        super().__init__(master)

        self.category = category
        self.entity = entity

        self.service = EntityService()
        self.category_service = CategoryService()

        self.title(f"Update {category}")
        self.geometry("600x700")
        self.resizable(False, False)
        self.configure(bg="#2E2E2E")

        self.selected_images = entity.images[:]
        self.extra_entries = {}
        self.result = None

        self.load_combo_data()
        self.build()

    def load_combo_data(self):
        self.authors = [
            row["AUTHOR"] for row in self.service.authors_repo.get_all()
        ]
        self.genres = [
            row["GENRE"] for row in self.service.genres_repo.get_all()
        ]

    def build(self):
        data = self.entity.to_dict()

        card = create_card(self, "Title")
        self.title_entry = create_entry(card, width=40)
        self.title_entry.insert(0, data.get("title", ""))

        card = create_card(self, "Categories")
        row = tk.Frame(card, bg="#232323")
        row.pack(fill="x", padx=10, pady=6)

        self.genres_list = create_listbox(row, self.genres, "Genres")
        self.authors_list = create_listbox(row, self.authors, "Authors")

        for i, g in enumerate(self.genres):
            if g in data.get("genres", []):
                self.genres_list.selection_set(i)

        for i, a in enumerate(self.authors):
            if a in data.get("authors", []):
                self.authors_list.selection_set(i)

        card = create_card(self, "Images")
        tk.Button(card,
                  text="Replace Images",
                  bg="#531253",
                  fg="white",
                  activebackground="#6A1A6A",
                  relief="flat",
                  padx=12,
                  pady=6,
                  command=self.pick_images).pack(anchor="w", padx=10, pady=8)

        card = create_card(self, "Publish Date")
        self.date_entry = create_date_entry(card)

        if data.get("date"):
            try:
                self.date_entry.set_date(
                    datetime.strptime(data["date"], "%Y-%m-%d"))
            except Exception as e:
                print(f"Date error: {e}")

        card = create_card(self, "Description")
        self.desc_entry = create_textbox(card, height=3)
        self.desc_entry.insert("1.0", data.get("description", ""))

        card = create_card(self, "Additional Fields")
        self.extra_entries = build_extra_fields(card, self.category)

        info = ENTITY_REGISTRY[self.category]
        for field in info["extra_fields"]:
            self.extra_entries[field].insert(0, data.get(field, ""))

        create_submit_button(self, self.on_submit)

    def pick_images(self):
        files = select_images_dialog()
        if files:
            self.selected_images = files

    def on_submit(self):
        info = ENTITY_REGISTRY[self.category]
        entity_cls = info["class"]

        data = {
            "title": self.title_entry.get().strip(),
            "genres": [self.genres_list.get(i) for i in self.genres_list.curselection()],
            "authors": [self.authors_list.get(i) for i in self.authors_list.curselection()],
            "images": self.selected_images,
            "date": self.date_entry.get_date().strftime("%Y-%m-%d"),
            "description": self.desc_entry.get("1.0", "end").strip()
        }

        for key in info["extra_fields"]:
            data[key] = self.extra_entries[key].get().strip() or None

        updated_entity = entity_cls(id=self.entity.id, **data)
        self.service.update_entity(updated_entity)
        self.result = updated_entity

        self.destroy()
