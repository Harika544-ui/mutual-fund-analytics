import sqlite3

conn = sqlite3.connect("bluestock_mf.db")

cursor = conn.cursor()

cursor.execute("SELECT COUNT(*) FROM mutual_funds")

count = cursor.fetchone()[0]

print("Total Rows:", count)

conn.close()