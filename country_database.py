#Stores and manages countries using Country Name as the primary 
import sqlite3

class CountryDatabaseManager:
    def __init__(self, db_name="countries.db"):
        self.db_name = db_name
        self.create_table()

#connect to the database
    def get_connection(self):
        return sqlite3.connect(self.db_name)

    #create table
    def create_table(self):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(""" CREATE TABLE IF NOT EXISTS countries (
            country_name TEXT PRIMARY KEY,
            capital TEXT NOT NULL,
            population INTEGER NOT NULL,
            area REAL NOT NULL
        )
        """)

            #create: insert countries
    def create_country(self, country):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
            INSERT INTO countries (country_name, capital, population, area)
            VALUES (?, ?, ?, ?)
            """, (country["country_name"], country["capital"], country["population"], country["area"]))
            return cursor.rowcount>0

    #read: get all countries
    def get_all_countries(self):
        with self.get_connection() as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM countries")
            return [dict(row) for row in cursor.fetchall()]


    #read: get country by name
    def get_country(self, country_name):
        with self.get_connection() as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM countries WHERE country_name=?", (country_name,))
            result = cursor.fetchone()
            return dict(result) if result else None

    #update: update country
    def update_country(self, country_name,update_data):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
            UPDATE countries
            SET capital=?, population=?, area=?
            WHERE country_name=?
            """, (update_data["capital"], update_data["population"], update_data["area"], country_name))
            return cursor.rowcount>0

        
    #delete: delete country
    def delete_country(self, country_name):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM countries WHERE country_name=?", (country_name,))
            return cursor.rowcount>0

   