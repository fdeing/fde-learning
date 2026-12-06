from fastapi import FastAPI
from pydantic import BaseModel
import sqlite3

app = FastAPI()

# 1. 定义一个“模具”，规定网页必须传 name 和 age 过来
class UserCreate(BaseModel):
    name: str
    age: int

# 2. 开一个 POST 窗口，专门接收网页传过来的数据
@app.post("/add_user")
def add_user(user: UserCreate):
    # 3. 连上数据库（如果你刚才跑过前面的代码，这个文件已经存在了）
    conn = sqlite3.connect('web_users.db')
    cursor = conn.cursor()
    
    # 4. 确保有这个表
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS user_info (
            id INTEGER PRIMARY KEY,
            name TEXT,
            age INTEGER
        )
    ''')
    
    # 5. 重点来了！把网页传进来的 user.name 和 user.age 填入问号处！
    cursor.execute("INSERT INTO user_info (name, age) VALUES (?, ?)", (user.name, user.age))
    
    # 6. 保存并关门
    conn.commit()
    conn.close()
    
    # 7. 给网页返回一个成功提示
    return {"msg": f"太棒了！{user.name} 的信息已存入数据库！"}