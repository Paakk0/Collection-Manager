import unittest
from app.database.connection import Connection


class TestConnection(unittest.TestCase):
    def test_execute(self):
        with Connection() as conn:
            result = conn.execute("SELECT * FROM CATEGORIES").fetchone()

        self.assertIsNotNone(
            result, "Query did not return the intended result")

    def test_count(self):
        category_table_count = 3
        with Connection() as conn:
            result = conn.count('CATEGORIES')

        self.assertEqual(category_table_count, result,
                         "Query did not return the inteded count")

    def test_inserting(self):
        with Connection() as conn:
            conn.execute(query="DELETE FROM CATEGORIES WHERE CATEGORY=?",
                         params=("test",))

            before = conn.count("CATEGORIES")
            conn.execute(query="INSERT INTO CATEGORIES(CATEGORY) VALUES(?)",
                         params=("test",))
            after = conn.count("CATEGORIES")

        self.assertEqual(before + 1, after)

    def test_deleting(self):
        with Connection() as conn:
            conn.execute(query="DELETE FROM CATEGORIES WHERE CATEGORY=?",
                         params=("test",))
            conn.execute(query="INSERT INTO CATEGORIES(CATEGORY) VALUES(?)",
                         params=("test",))

            before = conn.count("CATEGORIES")
            conn.execute(query="DELETE FROM CATEGORIES WHERE CATEGORY=?",
                         params=("test",))
            after = conn.count("CATEGORIES")

        self.assertEqual(before - 1, after)


if __name__ == "__main__":
    unittest.main()
