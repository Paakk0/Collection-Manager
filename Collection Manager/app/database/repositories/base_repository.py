from app.database.connection import Connection


class BaseRepository:
    def __init__(self, table: str):
        if not table.isidentifier():
            raise ValueError("Invalid table name")

        self.table = table
        self.columns = self.load_columns()

    def load_columns(self) -> tuple[str]:
        """Return column names for current table except ID"""
        with Connection() as conn:
            result = conn.execute(f"PRAGMA table_info({self.table})")
            cols = result.fetchall()
        return tuple(c["NAME"] for c in cols if c["NAME"] != "ID")

    def get(self, id: int):
        with Connection() as conn:
            result = conn.execute(query=f"SELECT * FROM {self.table} WHERE ID=?",
                                  params=(id,))
            return result.fetchone()

    def get_all(self):
        with Connection() as conn:
            result = conn.execute(f"SELECT * FROM {self.table}")
            return result.fetchall()

    def get_where(self, **kwargs):
        if not kwargs:
            raise ValueError("No conditions provided. Use \"get_all()\"")

        cols = [f"{col}=?" for col in kwargs]
        sql = f"SELECT * FROM {self.table} WHERE " + " AND ".join(cols)
        params = list(kwargs.values())

        with Connection() as conn:
            cur = conn.execute(sql, params)
            return cur.fetchall()

    def insert(self, *values):
        if len(values) != len(self.columns):
            raise IndexError("Incorrect number of parameters given")

        params = tuple(values)
        placeholders = ", ".join("?" for _ in self.columns)
        query = f"INSERT INTO {self.table} {self.columns} VALUES ({placeholders})"

        with Connection() as conn:
            conn.execute(query, params)
            return conn.cursor.lastrowid

    def update(self, id: int, **fields):
        if not fields:
            raise ValueError("No fields to update")

        for col in fields.keys():
            if col not in self.columns:
                raise ValueError(f"Invalid column: {col}")

        set_clause = ", ".join(f"{col}=?" for col in fields)
        params = (*fields.values(), id)
        query = f"UPDATE {self.table} SET {set_clause} WHERE ID=?"

        with Connection() as conn:
            conn.execute(query, params)

    def delete(self, id: int):
        query = f"DELETE FROM {self.table} WHERE ID=?"
        with Connection() as conn:
            conn.execute(query, (id,))

    def count(self) -> int:
        with Connection() as conn:
            return conn.count(self.table)
