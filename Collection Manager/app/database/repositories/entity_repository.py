from app.database.repositories.base_repository import BaseRepository
from app.database.connection import Connection


class EntityRepository(BaseRepository):
    def __init__(self):
        super().__init__("ENTITIES")

    def get_by_type(self, type_name: str):
        query = """
        SELECT 
            E.ID,
            E.TITLE,
            E.DATE,
            E.DESCRIPTION,
            E.TIME,
            E.PLATFORM,
            E.PAGES,
            T.TYPE,
            I.IMAGE
        FROM ENTITIES E
        JOIN ENTITY_TYPES T ON T.ID = E.ENTITY_TYPES_ID
        LEFT JOIN IMAGES I ON I.ENTITIES_ID = E.ID
        WHERE T.TYPE = ?
        ORDER BY E.TITLE ASC;
        """

        with Connection() as conn:
            result = conn.execute(query, (type_name,))
            return result.fetchall()

    def insert_link(self, table, entity_id, *ids):
        link_repo = BaseRepository(f'ENTITY_{table}')
        for id in ids:
            link_repo.insert(entity_id, id)

    def delete_link(self, table, entity_id):
        with Connection() as conn:
            conn.execute(query=f"DELETE FROM ENTITY_{table} WHERE ENTITY_ID=?",
                         params=(entity_id,))

    def update_link(self, table, entity_id, *ids):
        self.delete_link(table, entity_id)
        self.insert_link(table, entity_id, *ids)

    def delete_images(self, entity_id):
        with Connection() as conn:
            conn.execute(query=f"DELETE FROM IMAGES WHERE ENTITY_ID=?",
                         params=(entity_id,))
