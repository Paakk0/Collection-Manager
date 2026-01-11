from app.database.repositories.base_repository import BaseRepository


class CategoryService:
    def __init__(self):
        self.repo = BaseRepository("CATEGORIES")

    def get_all_categories(self):
        rows = self.repo.get_all()
        return [row["CATEGORY"] for row in rows] if rows else []

    def get_category_id(self, name):
        rows = self.repo.get_all()
        for row in rows:
            if row["CATEGORY"] == name:
                return row["ID"]
        return None
