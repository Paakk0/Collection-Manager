from tkinter import messagebox
from app.services.entity_service import EntityService


class DeleteForm:
    def __init__(self, entity_id):
        self.entity_service = EntityService()
        self.entity_id = entity_id
        self.result = False

    def confirm_delete(self):
        confirm = messagebox.askyesno(
            "Confirm", "Are you sure you want to delete this entity?")
        if confirm:
            self.entity_service.entity_repo.delete(self.entity_id)
            self.result = True
        return self.result
