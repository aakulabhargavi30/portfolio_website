import sqlite3

conn = sqlite3.connect('portfolio.db')
cursor = conn.cursor()

cursor.execute("DROP TABLE IF EXISTS projects")
cursor.execute('''
CREATE TABLE projects (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT NOT NULL
)
''')

cursor.execute('''
INSERT INTO projects (title, description) VALUES (?,?)
''', (
    "Subway Surfers Clone",
    "Endless runner game with obstacle detection and high score system using Unity Engine."
))

conn.commit()
conn.close()
print("Done - Now shows Subway Surfers")