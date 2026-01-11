import tkinter as tk
from tkcalendar import DateEntry
from app.services.entity_service import EntityService
from app.services.category_service import CategoryService
from app.database.models.entities import ENTITY_REGISTRY
from app.ui.forms.form_builder import *


class AddForm(tk.Toplevel):
    def __init__(self, master, category):
        super().__init__(master)

        # print(category)
        self.category = category
        self.service = EntityService()
        self.category_service = CategoryService()

        self.title(f"Add {category}")
        self.geometry("600x700")
        self.resizable(False, False)
        self.configure(bg="#2E2E2E")

        self.selected_images = []
        self.extra_entries = {}
        self.result = None

        self.load_combo_data()
        self.build()

    def load_combo_data(self):
        self.authors = [
            row["AUTHOR"] for row in self.service.authors_repo.get_all()]
        self.genres = [
            row["GENRE"] for row in self.service.genres_repo.get_all()]

    def build(self):
        card = create_card(self, "Title")
        self.title_entry = create_entry(card, width=40)

        card = create_card(self, "Categories")
        row = tk.Frame(card, bg="#232323")
        row.pack(fill="x", padx=10, pady=6)
        self.genres_list = create_listbox(row, self.genres, "Genres")
        self.authors_list = create_listbox(row, self.authors, "Authors")

        card = create_card(self, "Images")
        tk.Button(card,
                  text="Select Images",
                  bg="#531253",
                  fg="white",
                  activebackground="#6A1A6A",
                  relief="flat",
                  padx=12,
                  pady=6,
                  command=lambda: setattr(
                      self, "selected_images", select_images_dialog())
                  ).pack(anchor="w", padx=10, pady=8)

        card = create_card(self, "Publish Date")
        self.date_entry = create_date_entry(card)

        card = create_card(self, "Description")
        self.desc_entry = create_textbox(card, height=3)

        card = create_card(self, "Additional Fields")
        self.extra_entries = build_extra_fields(card, self.category)

        create_submit_button(self, self.on_submit)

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

        new_entity = entity_cls(id=None, **data)
        new_entity.id = self.service.insert_entity(new_entity)
        self.result = new_entity

        self.destroy()
