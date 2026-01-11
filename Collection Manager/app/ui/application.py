import tkinter as tk
from tkinter import messagebox
from app.ui.shared.topbar import Topbar
from app.ui.shared.sidebar import Sidebar
from app.ui.pages.content_grid import ContentGrid
from app.ui.pages.entity_details import EntityDetails

from app.services.entity_service import EntityService


class Application(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Collection Manager")
        self.state("zoomed")

        self.entity_service = EntityService()
        self.current_category = "Movies"
        self.selected_entity = None

        self.build()
        self.show_grid(self.current_category)

    def build(self):
        callbacks = {
            "add": self.add_entity,
            "edit": self.edit_entity,
            "delete": self.delete_entity,
            "filter": self.filter_entities
        }

        self.topbar = Topbar(self, callbacks)
        self.topbar.pack(fill="x", side="top")

        self.sidebar = Sidebar(self, select_callback=self.show_grid)
        self.sidebar.pack(fill="y", side="left")

        self.content_grid = ContentGrid(self)
        self.details = EntityDetails(self)

        self.content_grid.pack(fill="both", expand=True)

    def show_grid(self, category):
        self.details.forget()
        self.current_category = category
        entities = self.entity_service.get_entities_by_category(category)
        self.content_grid.pack(fill="both", expand=True)
        self.content_grid.display_entities(entities, self.current_category)
        self.selected_entity = None

    def show_details(self, entity):
        self.content_grid.forget()
        self.details.update_details(entity)
        self.details.pack(fill="both", expand=True)
        self.selected_entity = entity

    def add_entity(self):
        from app.ui.forms.add import AddForm

        form = AddForm(self, self.current_category)
        self.wait_window(form)

        if form.result:
            self.show_details(form.result)

    def edit_entity(self):
        from app.ui.forms.update import UpdateForm
        if not self.selected_entity:
            messagebox.showerror("Unknown entity", "Select an entity to edit")
            return

        form = UpdateForm(self, self.current_category, self.selected_entity)
        self.wait_window(form)

        if form.result:
            self.show_details(form.result)

    def delete_entity(self):
        from app.ui.forms.delete import DeleteForm
        delete_form = DeleteForm(self.selected_entity.id)
        delete_form.confirm_delete()
        self.show_grid(self.current_category)

    def filter_entities(self):
        from app.ui.forms.filter import FilterForm
        form = FilterForm(self, self.current_category)
        self.wait_window(form)

        self.content_grid.pack(fill="both", expand=True)
        self.content_grid.display_entities(
            form.result, self.current_category)
        self.selected_entity = None
