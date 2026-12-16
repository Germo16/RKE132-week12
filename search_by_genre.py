import sqlite3


def get_games_by_genre(genre_name):
    connection = sqlite3.connect("db/TopGamesDB.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT Game.name, Game.releaseYear, Genre.name
        FROM Game
        JOIN GenreInGame ON Game.id = GenreInGame.gameId
        JOIN Genre ON Genre.id = GenreInGame.genreId
        WHERE LOWER(Genre.name) = LOWER(?)
        ORDER BY Game.name;
    """, (genre_name,))

    games = cursor.fetchall()
    connection.close()

    return games


games = get_games_by_genre("Action")

for game in games:
    print(game)