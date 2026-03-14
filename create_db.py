import sqlite3

conn = sqlite3.connect('alumni.db')

conn.execute('''
CREATE TABLE IF NOT EXISTS alumni (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nama TEXT NOT NULL,
    prodi TEXT NOT NULL,
    tahun INTEGER NOT NULL,
    status TEXT DEFAULT 'Belum Dilacak'
)
''')

conn.close()

print("Database berhasil dibuat!")