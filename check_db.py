import sqlite3
conn = sqlite3.connect('web_users.db')
cursor=conn.cursor()
cursor.execute("SELECT*FROM user_info")
print("数据库里面的真实数据：",cursor.fetchall())
