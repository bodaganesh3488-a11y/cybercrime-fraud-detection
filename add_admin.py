import sqlite3

conn = sqlite3.connect("cybercrime.db")
cursor = conn.cursor()

cursor.execute("""
INSERT OR IGNORE INTO users(username, password, role)
VALUES('admin', 'admin123', 'admin')
""")

conn.commit()
conn.close()

print("Admin added successfully!")