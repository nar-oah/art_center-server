import psycopg
from pgvector.psycopg import register_vector


class DatabaseService:
    def __init__(self) -> None:
        self.conn = psycopg.connect()
        self.cursor = self.conn.cursor()
        register_vector(self.conn)

    def get_data(self, vector: list[float], limit: int) -> list[str]:
        query = """
            SELECT path 
            FROM art_center 
            ORDER BY vector <=> %s::vector 
            LIMIT %s;
        """
        self.cursor.execute(query, (vector, limit))
        results = self.cursor.fetchall()
        return [row[0] for row in results]
