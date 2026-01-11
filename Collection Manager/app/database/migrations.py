import sqlite3
import os
from connection import Connection


def create(conn: Connection):
    creation_queries = [
        """
        CREATE TABLE IF NOT EXISTS CATEGORIES(
            ID INTEGER PRIMARY KEY AUTOINCREMENT,
            CATEGORY TEXT
        );""",
        """
        CREATE TABLE IF NOT EXISTS ENTITIES(
            ID INTEGER PRIMARY KEY AUTOINCREMENT,
            TITLE TEXT,
            "DATE" TEXT,
            DESCRIPTION TEXT,
            TIME INTEGER,
            PLATFORM TEXT,
            PAGES INTEGER,
            CATEGORY_ID INTEGER,
            FOREIGN KEY (CATEGORY_ID) REFERENCES CATEGORIES(ID) ON DELETE CASCADE
        );""",
        """
        CREATE TABLE IF NOT EXISTS AUTHORS(
            ID INTEGER PRIMARY KEY AUTOINCREMENT,
            AUTHOR TEXT
        );""",
        """
        CREATE TABLE IF NOT EXISTS GENRES(
            ID INTEGER PRIMARY KEY AUTOINCREMENT,
            GENRE TEXT
        );""",
        """
        CREATE TABLE IF NOT EXISTS ENTITY_AUTHORS(
            ENTITY_ID INTEGER,
            AUTHORS_ID INTEGER,
            PRIMARY KEY (ENTITY_ID, AUTHORS_ID),
            FOREIGN KEY (ENTITY_ID) REFERENCES ENTITIES(ID) ON DELETE CASCADE,
            FOREIGN KEY (AUTHORS_ID) REFERENCES AUTHORS(ID) ON DELETE CASCADE
        );""",
        """
        CREATE TABLE IF NOT EXISTS ENTITY_GENRES(
            ENTITY_ID INTEGER,
            GENRES_ID INTEGER,
            PRIMARY KEY (ENTITY_ID, GENRES_ID),
            FOREIGN KEY (ENTITY_ID) REFERENCES ENTITIES(ID) ON DELETE CASCADE,
            FOREIGN KEY (GENRES_ID) REFERENCES GENRES(ID) ON DELETE CASCADE
        );""",
        """
        CREATE TABLE IF NOT EXISTS IMAGES(
            ID INTEGER PRIMARY KEY AUTOINCREMENT,
            IMAGE TEXT,
            ENTITY_ID INTEGER,
            FOREIGN KEY (ENTITY_ID) REFERENCES ENTITIES(ID) ON DELETE CASCADE
        );"""
    ]
    try:
        for query in creation_queries:
            try:
                conn.execute(query)
            except sqlite3.Error as e:
                print(f"[ERROR] Failed to execute creation query: {e}")
                break
        else:
            print(" - CREATION COMPLETE")
    except Exception as e:
        print(f"[ERROR] Unexpected error during table creation: {e}")


def insert(conn: Connection):
    # ---CATEGORIES---
    categories = ["Movies", "Games", "Books"]
    if conn.count("CATEGORIES") == 0:
        for category in categories:
            conn.execute(query="INSERT INTO CATEGORIES(CATEGORY) VALUES(?)",
                         params=(category,))

    # ---AUTHORS---
    authors = [
        'Christopher Nolan', 'Lana Wachowski', 'Lilly Wachowski', 'Quentin Tarantino', 'Mario Puzo',
        'CD Projekt Red', 'Bungie', 'Santa Monica Studio', 'Nintendo',
        'George Orwell', 'J.K. Rowling', 'Harper Lee', 'J.R.R. Tolkien', 'Aldous Huxley'
    ]
    author_ids = {}
    if conn.count("AUTHORS") == 0:
        for author in authors:
            author_id = conn.execute(query="INSERT INTO AUTHORS(AUTHOR) VALUES(?)",
                                     params=(author,)).lastrowid
            author_ids[author] = author_id

    # ---GENRES---
    genres = ['Action', 'Sci-Fi', 'Adventure', 'Crime',
              'Fantasy', 'RPG', 'Dystopian', 'Comedy']
    genre_ids = {}
    if conn.count("GENRES") == 0:
        for genre in genres:
            genre_id = conn.execute(query="INSERT INTO GENRES(GENRE) VALUES(?)",
                                    params=(genre,)).lastrowid
            genre_ids[genre] = genre_id

    # ---ENTITIES---
    entities_data = [
        # Movies
        ('Inception', '2010-07-16', 'Dream heist', 150, None, None, 1),
        ('The Matrix', '1999-03-31', 'Sci-Fi action', 150, None, None, 1),
        ('Interstellar', '2014-11-07', 'Space exploration', 200, None, None, 1),
        ('Pulp Fiction', '1994-10-14', 'Crime story', 150, None, None, 1),
        ('The Godfather', '1972-03-24', 'Mafia drama', 200, None, None, 1),
        # Games
        ('The Witcher 3', '2015-05-19', 'RPG adventure', None, 'PC', None, 2),
        ('Halo Infinite', '2021-12-08', 'FPS sci-fi', None, 'Xbox', None, 2),
        ('God of War', '2018-04-20', 'Action adventure', None, 'PS4', None, 2),
        ('Cyberpunk 2077', '2020-12-10', 'Open world RPG', None, 'PC', None, 2),
        ('Legend of Zelda', '2017-03-03', 'RPG adventure', None, 'Switch', None, 2),
        # Books
        ('1984', '1949-06-08', 'Dystopian classic', None, None, 350, 3),
        ('Harry Potter', '1997-06-26', 'Wizarding adventure', None, None, 250, 3),
        ('To Kill a bird', '1960-07-11', 'Social novel', None, None, 300, 3),
        ('The Hobbit', '1937-09-21', 'Fantasy adventure', None, None, 300, 3),
        ('Brave New World', '1932-08-01', 'Dystopian classic', None, None, 300, 3),
        ('1984', '1949-06-08', 'Dystopian classic', None, None, 350, 3),
        ('Harry Potter', '1997-06-26', 'Wizarding adventure', None, None, 250, 3),
        ('To Kill a bird', '1960-07-11', 'Social novel', None, None, 300, 3),
        ('The Hobbit', '1937-09-21', 'Fantasy adventure', None, None, 300, 3),
        ('Brave New World', '1932-08-01', 'Dystopian classic', None, None, 300, 3),
        ('1984', '1949-06-08', 'Dystopian classic', None, None, 350, 3),
        ('Harry Potter', '1997-06-26', 'Wizarding adventure', None, None, 250, 3),
        ('To Kill a bird', '1960-07-11', 'Social novel', None, None, 300, 3),
        ('The Hobbit', '1937-09-21', 'Fantasy adventure', None, None, 300, 3),
        ('Brave New World', '1932-08-01', 'Dystopian classic', None, None, 300, 3),
        ('1984', '1949-06-08', 'Dystopian classic', None, None, 350, 3),
        ('Harry Potter', '1997-06-26', 'Wizarding adventure', None, None, 250, 3),
        ('To Kill a bird', '1960-07-11', 'Social novel', None, None, 300, 3),
        ('The Hobbit', '1937-09-21', 'Fantasy adventure', None, None, 300, 3),
        ('Brave New World', '1932-08-01', 'Dystopian classic', None, None, 300, 3),
        ('1984', '1949-06-08', 'Dystopian classic', None, None, 350, 3),
        ('Harry Potter', '1997-06-26', 'Wizarding adventure', None, None, 250, 3),
        ('To Kill a bird', '1960-07-11', 'Social novel', None, None, 300, 3),
        ('The Hobbit', '1937-09-21', 'Fantasy adventure', None, None, 300, 3),
        ('Brave New World', '1932-08-01', 'Dystopian classic', None, None, 300, 3),
        ('1984', '1949-06-08', 'Dystopian classic', None, None, 350, 3),
        ('Harry Potter', '1997-06-26', 'Wizarding adventure', None, None, 250, 3),
        ('To Kill a bird', '1960-07-11', 'Social novel', None, None, 300, 3),
        ('The Hobbit', '1937-09-21', 'Fantasy adventure', None, None, 300, 3),
        ('Brave New World', '1932-08-01', 'Dystopian classic', None, None, 300, 3),
        ('1984', '1949-06-08', 'Dystopian classic', None, None, 350, 3),
        ('Harry Potter', '1997-06-26', 'Wizarding adventure', None, None, 250, 3),
        ('To Kill a bird', '1960-07-11', 'Social novel', None, None, 300, 3),
        ('The Hobbit', '1937-09-21', 'Fantasy adventure', None, None, 300, 3),
        ('Brave New World', '1932-08-01', 'Dystopian classic', None, None, 300, 3),
        ('1984', '1949-06-08', 'Dystopian classic', None, None, 350, 3),
        ('Harry Potter', '1997-06-26', 'Wizarding adventure', None, None, 250, 3),
        ('To Kill a bird', '1960-07-11', 'Social novel', None, None, 300, 3),
        ('The Hobbit', '1937-09-21', 'Fantasy adventure', None, None, 300, 3),
        ('Brave New World', '1932-08-01', 'Dystopian classic', None, None, 300, 3),
        ('1984', '1949-06-08', 'Dystopian classic', None, None, 350, 3),
        ('Harry Potter', '1997-06-26', 'Wizarding adventure', None, None, 250, 3),
        ('To Kill a bird', '1960-07-11', 'Social novel', None, None, 300, 3),
        ('The Hobbit', '1937-09-21', 'Fantasy adventure', None, None, 300, 3),
        ('Brave New World', '1932-08-01', 'Dystopian classic', None, None, 300, 3),
        ('1984', '1949-06-08', 'Dystopian classic', None, None, 350, 3),
        ('Harry Potter', '1997-06-26', 'Wizarding adventure', None, None, 250, 3),
        ('To Kill a bird', '1960-07-11', 'Social novel', None, None, 300, 3),
        ('The Hobbit', '1937-09-21', 'Fantasy adventure', None, None, 300, 3),
        ('Brave New World', '1932-08-01', 'Dystopian classic', None, None, 300, 3),
    ]

    entity_links = [
        ([1], [1, 2]),
        ([2, 3], [1, 2]),
        ([1], [2, 3]),
        ([4], [4, 1]),
        ([5], [4]),
        ([6], [6, 3]),
        ([7], [1, 2]),
        ([8], [1, 3]),
        ([6], [6, 2]),
        ([9], [3, 6]),
        ([10], [7, 2]),
        ([11], [5, 3]),
        ([12], [4]),
        ([13], [5, 3]),
        ([14], [7, 2]),
        ([10], [7, 2]),
        ([11], [5, 3]),
        ([12], [4]),
        ([13], [5, 3]),
        ([14], [7, 2]),
        ([10], [7, 2]),
        ([11], [5, 3]),
        ([12], [4]),
        ([13], [5, 3]),
        ([14], [7, 2]),
        ([10], [7, 2]),
        ([11], [5, 3]),
        ([12], [4]),
        ([13], [5, 3]),
        ([14], [7, 2]),
        ([10], [7, 2]),
        ([11], [5, 3]),
        ([12], [4]),
        ([13], [5, 3]),
        ([14], [7, 2]),
        ([10], [7, 2]),
        ([11], [5, 3]),
        ([12], [4]),
        ([13], [5, 3]),
        ([14], [7, 2]),
        ([10], [7, 2]),
        ([11], [5, 3]),
        ([12], [4]),
        ([13], [5, 3]),
        ([14], [7, 2]),
        ([10], [7, 2]),
        ([11], [5, 3]),
        ([12], [4]),
        ([13], [5, 3]),
        ([14], [7, 2]),
        ([10], [7, 2]),
        ([11], [5, 3]),
        ([12], [4]),
        ([13], [5, 3]),
        ([14], [7, 2]),
        ([10], [7, 2]),
        ([11], [5, 3]),
        ([12], [4]),
        ([13], [5, 3]),
        ([14], [7, 2]),
    ]

    for entity_data, (auth_list, genre_list) in zip(entities_data, entity_links):
        entity_id = conn.execute(query="INSERT INTO ENTITIES(TITLE, DATE, DESCRIPTION, TIME, PLATFORM, PAGES, CATEGORY_ID) VALUES(?,?,?,?,?,?,?)",
                                 params=entity_data).lastrowid

        # ---ENTITY_AUTHORS---
        for author_id in auth_list:
            conn.execute(query="INSERT INTO ENTITY_AUTHORS(ENTITY_ID, AUTHORS_ID) VALUES(?,?)",
                         params=(entity_id, author_id))

        # ---ENTITY_GENRES---
        for genre_id in genre_list:
            conn.execute(query="INSERT INTO ENTITY_GENRES(ENTITY_ID, GENRES_ID) VALUES(?,?)",
                         params=(entity_id, genre_id))

    print(" - INSERTION COMPLETE O_O")


def drop():
    path = 'collection_manager.db'
    try:
        if os.path.exists(path):
            os.remove(path)
        print(" - DATABASE DROPPED")
    except PermissionError:
        print("[ERROR] Permission denied while deleting database.")
    except Exception as e:
        print(f"[ERROR] Unexpected error while dropping database: {e}")


if __name__ == "__main__":
    drop()
    with Connection() as conn:
        create(conn)
        insert(conn)
