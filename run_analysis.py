import os
import pathlib
import psycopg2

DATABASE_URL="postgresql://potato:blob@localhost:5432/megabase0"
DB_URL = os.environ.get("DATABASE_URL", "dbname=megabase0")

ANALYSES = pathlib.Path(__file__).resolve().parent / "analyses.sql"

connection = psycopg2.connect(DB_URL)
cursor = connection.cursor()
cursor.execute(ANALYSES.read_text())
print(cursor.fetchall())