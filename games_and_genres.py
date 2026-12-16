import sqlite3

connection = sqlite3.connect("db/TopGamesDB.db")
cursor = connection.cursor()

cursor.execute("""
    SELECT Game.name, Genre.name
    FROM Game
    JOIN GenreInGame ON Game.id = GenreInGame.gameId
    JOIN Genre ON Genre.id = GenreInGame.genreId
    ORDER BY Game.name, Genre.name;
""")

games = cursor.fetchall()

for game in games:
    print(game)

connection.close()