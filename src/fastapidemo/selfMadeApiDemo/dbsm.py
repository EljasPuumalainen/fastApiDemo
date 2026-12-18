from sqlalchemy import create_engine, text
from dotenv import load_dotenv
import os
load_dotenv()


class DatabaseManager:
    def __init__(self):
        db_url = os.getenv('DATABASE_URL')
        if not db_url:
            raise ValueError("DATABASE_URL is missing from .env file")
        self.engine = create_engine(db_url)
    

    def init_db(self, create_table_sql: str, seed_sql: str | None = None):
        with self.engine.begin() as conn:
            conn.execute(text(create_table_sql))
            if seed_sql:
                count = conn.execute(text("SELECT COUNT(*) FROM todos;")).scalar_one()
                if count == 0:
                    conn.execute(text(seed_sql))

        
    def write(self, query:str, params: dict):
        try:
            with self.engine.connect() as conn:
                conn.execute(text(query), params)
                conn.commit()
        except Exception as e:
            print(f"Something went wrong: {e}")

    def read(self, query:str):
            try:
                with self.engine.connect() as conn:
                        result = conn.execute(text(query))
                        return result.mappings().all()

            except Exception as e:
                    raise print(f"Something went wrong: {e}")

    def delete(self, query:str, params):
        with self.engine.connect() as conn:
                result = conn.execute(text(query), params).mappings().all()
                conn.commit()
                return result

    def update(self, query:str, params):
        with self.engine.connect() as conn:
                conn.execute(text(query), params)
                conn.commit()
