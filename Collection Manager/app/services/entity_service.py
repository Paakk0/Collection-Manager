from app.database.repositories.base_repository import BaseRepository
from app.database.repositories.entity_repository import EntityRepository
from app.database.models.entities import *
from app.services.category_service import CategoryService


class EntityService:
    def __init__(self):
        self.category_service = CategoryService()
        self.entity_repo = EntityRepository()
        self.authors_repo = BaseRepository("AUTHORS")
        self.genres_repo = BaseRepository("GENRES")
        self.entity_authors_repo = BaseRepository("ENTITY_AUTHORS")
        self.entity_genres_repo = BaseRepository("ENTITY_GENRES")
        self.images_repo = BaseRepository("IMAGES")

    def get_entities_by_category(self, category):
        category_id = self.category_service.get_category_id(category)
        all_entities = self.entity_repo.get_all()
        filtered_entities = [
            e for e in all_entities if e["CATEGORY_ID"] == category_id]
        entity_objects = []

        for raw_entity in filtered_entities:
            type_row = self.category_service.repo.get(
                raw_entity["CATEGORY_ID"])
            category = type_row["CATEGORY"] if type_row else "Entity"

            entity_cls = ENTITY_REGISTRY.get(category)["class"]

            # ---AUTHROS---
            author_links = [row["AUTHORS_ID"] for row in self.entity_authors_repo.get_all()
                            if row["ENTITY_ID"] == raw_entity["ID"]]
            authors = [
                self.authors_repo.get(id)["AUTHOR"] for id in author_links]

            # ---GENHRES---
            genre_links = [row["GENRES_ID"] for row in self.entity_genres_repo.get_all()
                           if row["ENTITY_ID"] == raw_entity["ID"]]
            genres = [
                self.genres_repo.get(id)["GENRE"]for id in genre_links]

            # ---IMAGES---
            images = [
                row["IMAGE"] for row in self.images_repo.get_all() if row["ENTITY_ID"] == raw_entity["ID"]]

            extra_fields = {}
            for field in ENTITY_REGISTRY.get(category)["extra_fields"]:
                if field.upper() in raw_entity.keys():
                    extra_fields[field] = raw_entity[field]

            entity = entity_cls(id=raw_entity["ID"],
                                title=raw_entity["TITLE"],
                                genres=genres,
                                authors=authors,
                                images=images,
                                date=raw_entity["DATE"],
                                description=raw_entity["DESCRIPTION"],
                                **extra_fields)
            entity_objects.append(entity)

        return entity_objects

    def insert_entity(self, entity: Entity) -> int:
        data = entity.to_dict()
        ignore = {"authors", "genres", "images", "id"}

        entity_data = []
        for col in self.entity_repo.columns:

            if col == "CATEGORY_ID":
                entity_data.append(self.category_service.get_category_id(
                    f"{type(entity).__name__}s"))

            else:
                key = col.lower()
                if key in data and key not in ignore:
                    entity_data.append(data[key])
                else:
                    entity_data.append(None)

        new_entity_id = self.entity_repo.insert(*entity_data)

        # ---AUTHORS---
        author_ids = []
        for author in data.get("authors", []):
            row = next((a for a in self.authors_repo.get_all()
                       if a["AUTHOR"] == author), None)
            author_ids.append(
                row["ID"] if row else self.authors_repo.insert(author))
        self.entity_repo.insert_link("AUTHORS", new_entity_id, *author_ids)

        # ---GENRES---
        genre_ids = []
        for genre in data.get("genres", []):
            row = next((g for g in self.genres_repo.get_all()
                       if g["GENRE"] == genre), None)
            genre_ids.append(
                row["ID"] if row else self.genres_repo.insert(genre))
        self.entity_repo.insert_link("GENRES", new_entity_id, *genre_ids)

        # ---IMAGES---
        for img in data.get("images", []):
            self.images_repo.insert(img, new_entity_id)

        return new_entity_id

    def update_entity(self, entity: Entity):
        if entity.id is None:
            raise ValueError("Cannot update entity with no ID")

        data = entity.to_dict()
        update_fields = {}

        for col in self.entity_repo.columns:
            key = col.lower()

            if col == "CATEGORY_ID":
                update_fields[col] = self.category_service.get_category_id(
                    f"{type(entity).__name__}s")

            elif key in ("authors", "genres", "images", "id"):
                continue

            else:
                update_fields[col] = data.get(key)

        self.entity_repo.update(entity.id, **update_fields)

        # ---AUTHORS---
        author_ids = []
        for author in entity.authors:
            row = next((a for a in self.authors_repo.get_all()
                       if a["AUTHOR"] == author), None)
            author_ids.append(
                row["ID"] if row else self.authors_repo.insert(author))
        self.entity_repo.update_link("AUTHORS", entity.id, *author_ids)

        # ---GENRES---
        genre_ids = []
        for genre in entity.genres:
            row = next((g for g in self.genres_repo.get_all()
                       if g["GENRE"] == genre), None)
            genre_ids.append(
                row["ID"] if row else self.genres_repo.insert(genre))
        self.entity_repo.update_link("GENRES", entity.id, *genre_ids)

        # ---IMAGES---
        self.entity_repo.delete_images(entity.id)
        for image_path in entity.images:
            self.images_repo.insert(image_path, entity.id)

    def get_default_image(self, entity: Entity):
        if entity.images:
            return entity.images[0]
        return "app/assets/default_entity_image.png"
