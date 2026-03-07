import sqlite3

def get_connection():
    conn = sqlite3.connect("database/crop_disease.db")
    return conn

def get_disease_info(disease_name):

    conn = get_connection()
    cursor = conn.cursor()

    query = "SELECT * FROM diseases WHERE name=?"
    cursor.execute(query,(disease_name,))

    result = cursor.fetchone()

    conn.close()

    return result
import sqlite3

conn = sqlite3.connect("database/crop_disease.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE diseases(
id INTEGER PRIMARY KEY,
name TEXT,
crop TEXT,
pesticide TEXT,
description TEXT
)
""")

cursor.execute("""
INSERT INTO diseases VALUES
(1,'Tomato Late Blight','Tomato','Chlorothalonil','Fungal disease affecting leaves')
""")

conn.commit()
conn.close()