class Entity:
    def __init__(self, id, title, genres, authors, images, date, description):
        self.id = id
        self.title = title
        self.genres = genres
        self.authors = authors
        self.images = images
        self.date = date
        self.description = description

    def to_dict(self):
        data = {
            "id": self.id,
            "title": self.title,
            "genres": self.genres,
            "authors": self.authors,
            "images": self.images,
            "date": self.date,
            "description": self.description
        }

        for key, value in self.__dict__.items():
            if key not in ("id", "title", "genres", "authors", "images", "date", "description"):
                data[key] = value

        return data

    def get_default_image(self):
        if len(self.images) > 0:
            return self.images[0]
        return 'assets/default_entity_image.png'


ENTITY_REGISTRY = {}


def register_new_entity(name: str, extra_fields=[]):
    def decorator(cls):
        ENTITY_REGISTRY[name.capitalize()] = {
            'class': cls,
            'extra_fields': extra_fields
        }
        return cls
    return decorator


@register_new_entity('Movies', ['time'])
class Movie(Entity):
    def __init__(self, id, title, genres, authors, images, date, description, time):
        super().__init__(id, title, genres, authors, images, date, description)
        self.time = time


@register_new_entity('Games', ['platform'])
class Game(Entity):
    def __init__(self, id, title, genres, authors, images, date, description, platform):
        super().__init__(id, title, genres, authors, images, date, description)
        self.platform = platform


@register_new_entity('Books', ['pages'])
class Book(Entity):
    def __init__(self, id, title, genres, authors, images, date, description, pages):
        super().__init__(id, title, genres, authors, images, date, description)
        self.pages = pages
