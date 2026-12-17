import sqlite3
from contextlib import closing

rows = [("Mon", 2), ("Tue", 4), ("Wed", 6)]
with closing(sqlite3.connect(":memory:")) as db:
    db.execute("CREATE TABLE daily(day, n)")
    insert = "INSERT INTO daily VALUES (?, ?)"
    db.executemany(insert, rows)
    sql = "SELECT day, n FROM daily WHERE n >= ?"
    sql += " ORDER BY n"
    for day, n in db.execute(sql, (4,)):
        print(day, n)
