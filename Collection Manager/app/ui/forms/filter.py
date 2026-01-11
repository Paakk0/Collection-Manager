import tkinter as tk
from app.services.entity_service import EntityService
from app.database.models.entities import ENTITY_REGISTRY
from app.ui.forms.form_builder import *
from app.database.connection import Connection


class FilterForm(tk.Toplevel):
    def __init__(self, master, category: str):
        super().__init__(master)

        self.service = EntityService()
        self.result = None
        self.category = category

        self.title("Filter Entities")
        self.geometry("600x600")
        self.resizable(False, False)
        self.configure(bg="#2E2E2E")

        self.load_combo_data()
        self.build()

    def load_combo_data(self):
        self.authors = [row["AUTHOR"]
                        for row in self.service.authors_repo.get_all()]
        self.genres = [row["GENRE"]
                       for row in self.service.genres_repo.get_all()]

    def build(self):
        card = create_card(self, "Title Contains")
        self.title_entry = create_entry(card, width=40)

        card = create_card(self, "Categories")
        row = tk.Frame(card, bg="#232323")
        row.pack(fill="x", padx=10, pady=6)

        self.genres_list = create_listbox(row, self.genres, "Genres")
        self.authors_list = create_listbox(row, self.authors, "Authors")

        card = create_card(self, "Match Mode")
        self.match_mode = tk.IntVar(value=1)

        tk.Radiobutton(card,
                       text="Match All",
                       bg="#232323",
                       fg="white",
                       selectcolor="#232323",
                       variable=self.match_mode,
                       value=1).pack(anchor="w", padx=14, pady=2)
        tk.Radiobutton(card,
                       text="Match Any",
                       bg="#232323",
                       fg="white",
                       selectcolor="#232323",
                       variable=self.match_mode,
                       value=0).pack(anchor="w", padx=14, pady=2)

        create_submit_button(self, self.on_submit)

    def on_submit(self):
        title_filter = self.title_entry.get().strip().lower()
        genres_filter = [self.genres_list.get(
            i) for i in self.genres_list.curselection()]
        authors_filter = [self.authors_list.get(
            i) for i in self.authors_list.curselection()]

        category_id = self.service.category_service.get_category_id(
            self.category)

        with Connection() as conn:
            rows = conn.execute(query="SELECT * FROM ENTITIES WHERE CATEGORY_ID=?",
                                params=(category_id,)).fetchall()

        filtered_entities = []
        info = ENTITY_REGISTRY[self.category]

        for row in rows:
            entity_authors = [
                self.service.authors_repo.get(a["AUTHORS_ID"])["AUTHOR"] for a in self.service.entity_authors_repo.get_where(ENTITY_ID=row["ID"])]
            entity_genres = [
                self.service.genres_repo.get(g["GENRES_ID"])["GENRE"] for g in self.service.entity_genres_repo.get_where(ENTITY_ID=row["ID"])]

            extra_field_values = {f: row[f.upper()]
                                  for f in info["extra_fields"]}

            checks = []

            if title_filter:
                title = row["TITLE"].lower()
                title_result = title_filter in title or title_filter == title
                print(f"{title=}\n{title_filter=}\n{title_result=}")
                checks.append(title_result)
            if genres_filter:
                print(
                    f"{genres_filter=}\n{entity_genres=}\n{any(g in entity_genres for g in genres_filter)=}")
                checks.append(any(g in entity_genres for g in genres_filter))
            if authors_filter:
                checks.append(any(a in entity_authors for a in authors_filter))
            for value in extra_field_values.values():
                if isinstance(value, str) and title_filter:
                    checks.append(title_filter in value.lower())

            if self.match_mode.get():
                include_entity = all(checks)
            else:
                include_entity = any(checks)

            if include_entity:
                kwargs = {
                    "id": row["ID"],
                    "title": row["TITLE"],
                    "description": row["DESCRIPTION"],
                    "date": row["DATE"],
                    "authors": entity_authors,
                    "genres": entity_genres,
                    "images": [],
                    **extra_field_values
                }

                filtered_entities.append(info["class"](**kwargs))

        self.result = filtered_entities
        self.destroy()
