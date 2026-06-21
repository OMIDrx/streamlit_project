import sqlite3

DB_NAME = 'MoviesInfo.db'
#--------------------------------------------------------
def create_table():
    query = '''CREATE TABLE IF NOT EXISTS movies(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        year TEXT,
        country TEXT,
        imdb_rate REAL
    )'''
    
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor() #abzar SQL baraye ejra dastor (query)
    cursor.execute(query) # ejra dastor (sakht jadval)
    conn.commit() #save
    conn.close() # jolo giri az hadar raftn manabe
#--------------------------------------------------------
def insert_record(title, year, country, imdb_rate):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO movies(title,year,country,imdb_rate) VALUES(?,?,?,?)",
        (title, year, country, imdb_rate)
    )
    
    conn.commit()
    conn.close()
#--------------------------------------------------------
def get_all_movies():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM movies")
    data = cursor.fetchall() #gereftan hame record ha
    conn.close()
    return data
#--------------------------------------------------------
def delete_movie(movie_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    cursor.execute("DELETE FROM movies WHERE id = ?", (movie_id,))
    
    conn.commit()
    conn.close()
#--------------------------------------------------------
def update_movie(movie_id, title, year, country, imdb_rate):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    cursor.execute('''
    UPDATE movies
    SET title=?, year=?, country=?, imdb_rate=? WHERE id=?
    ''', (title, year, country, imdb_rate, movie_id))
    
    conn.commit()
    conn.close()
#-------------------------------------------------------
def delete_all_movies():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    cursor.execute("DELETE FROM movies")
    
    conn.commit()
    conn.close()