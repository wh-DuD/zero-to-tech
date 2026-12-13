import sqlite3
import pandas as pd

DB_FILE = "history.db"

def get_conn():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn

def execute(sql):
    conn = sqlite3.connect(DB_FILE)
    try:
        df = pd.read_sql_query(sql, conn)
    finally:
        conn.close()
    print(df)

def execute_origin(sql):
    conn = get_conn()
    cur = conn.cursor()
    rows = cur.execute(sql).fetchall()

    conn.close()
    records = []
    for row in rows:
        records.append(dict(row))

    print(records)

def main():
    while(True):
        try:
            print("请输入sql语句, 输入q退出")
            sql = input()
            if sql == "q":
                break
            else:
                execute_origin(sql)
        except:
            print("错了, 再来")

if __name__ == "__main__":
    main()