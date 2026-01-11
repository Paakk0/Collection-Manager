import sqlite3


class Connection:
    def __init__(self, database='collection_manager.db'):
        self.connection = sqlite3.connect(database)
        self.connection.row_factory = sqlite3.Row
        self.cursor = self.connection.cursor()

    def execute(self, query: str, params: tuple = ()) -> sqlite3.Cursor:
        try:
            self.cursor.execute(query, params)
            self.connection.commit()
            return self.cursor
        except sqlite3.Error:
            self.connection.rollback()
            raise

    def count(self, table) -> int:
        with Connection() as conn:
            result = conn.execute(f"SELECT COUNT(*) FROM {table}")
            return result.fetchone()[0]

    def __enter__(self):
        self.execute("PRAGMA foreign_keys = ON;")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.connection.close()
