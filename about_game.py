import sqlite3

connection = sqlite3.connect("db/TopGamesDB.db")
cursor = connection.cursor()

cursor.execute("""
    SELECT id, name, releaseYear
    FROM Game
    ORDER BY releaseYear;
""")

games = cursor.fetchall()

for game in games:
    print(game)

connection.close()