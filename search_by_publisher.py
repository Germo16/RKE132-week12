import sqlite3


def get_games_by_publisher(publisher_name):
    connection = sqlite3.connect("db/TopGamesDB.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT Game.name, Publisher.name
        FROM Game
        JOIN GamePublisher ON Game.id = GamePublisher.gameId
        JOIN Publisher ON Publisher.id = GamePublisher.publisherId
        WHERE LOWER(Publisher.name) = LOWER(?)
        ORDER BY Game.name;
    """, (publisher_name,))

    games = cursor.fetchall()
    connection.close()

    return games


games = get_games_by_publisher("Nintendo")

for game in games:
    print(game)