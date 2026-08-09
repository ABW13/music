import sqlite3
# Connect to database
connection = sqlite3.connect("music.db")
cursor = connection.cursor()
# Enable foreign key enforcement
cursor.execute("PRAGMA foreign_keys = ON")
print("Connected to the music database.")
# Create artists table
cursor.execute("""
CREATE TABLE IF NOT EXISTS artists (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    genre TEXT
)
""")
# Create albums table
cursor.execute("""
CREATE TABLE IF NOT EXISTS albums (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    year INTEGER,
    artist_id INTEGER,
    FOREIGN KEY (artist_id) REFERENCES artists(id)
)
""")
connection.commit()
print("Tables created.")
# Insert artists
artists = [
    ("Taylor Swift", "Pop"),
    ("Kendrick Lamar", "Hip-Hop"),
    ("Adele", "Soul")
]
cursor.executemany(
    "INSERT INTO artists (name, genre) VALUES (?, ?)",
    artists
)
connection.commit()
print("Artists inserted.")
# Get artist IDs
cursor.execute("SELECT id, name FROM artists")
artist_rows = cursor.fetchall()
artist_ids = {name: artist_id for artist_id, name in artist_rows}
# Insert albums
albums = [
    ("1989", 2014, artist_ids["Taylor Swift"]),
    ("Midnights", 2022, artist_ids["Taylor Swift"]),
    ("DAMN.", 2017, artist_ids["Kendrick Lamar"]),
    ("To Pimp a Butterfly", 2015, artist_ids["Kendrick Lamar"]),
    ("25", 2015, artist_ids["Adele"]),
]
cursor.executemany(
    "INSERT INTO albums (title, year, artist_id) VALUES (?, ?, ?)",
    albums
)
connection.commit()
print("Albums inserted.")
# Query and print albums with artist names
cursor.execute("""
SELECT albums.title, albums.year, artists.name
FROM albums
JOIN artists ON albums.artist_id = artists.id
""")
rows = cursor.fetchall()
print("\nAlbums in the collection:")
for title, year, artist in rows:
    print(f'"{title}" ({year}) belongs to {artist}')
# Close connection
connection.close()
print("\nConnection to the music database closed.")