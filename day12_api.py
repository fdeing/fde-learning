from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
import sqlite3
from fastapi.openapi.docs import get_swagger_ui_html
from fastapi.responses import HTMLResponse

# 1. 关掉默认的白屏页面
app = FastAPI(docs_url=None) 

def get_db():
    conn=sqlite3.connect('web_users.db')
    return conn
# 2. 定义数据模板
class UserCreate(BaseModel):
    name: str
    age: int

# 3. 存数据的接口（这里加了防弹衣）
@app.post("/add_user")
def add_user(user: UserCreate):
    try:
        conn =get_db()
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS user_info (
                id INTEGER PRIMARY KEY,
                name TEXT,
                age INTEGER
            )
        ''')
        cursor.execute("INSERT INTO user_info (name, age) VALUES (?, ?)", (user.name, user.age))
        conn.commit()
        conn.close()
        
        return {"msg": f"太棒了！{user.name} 的信息已存入数据库！"}
    
    except Exception as e:
        # 如果数据库炸了，不会崩溃，会返回这个错误
        return {"error": f"服务器开小差了：{str(e)}"}
@app.delete("/delete_user/{user_id}")
def delete_user(user_id:int):
    try:
        conn=get_db()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM user_info WHERE id = ?",(user_id,))
        conn.commit()
        if cursor.rowcount==0:
            conn.close()
            raise HTTPException(status_code=404,detail="用户不存在")
        conn.close()
        return{"msg":f"用户{user_id}已删除"}
    except HTTPException:
            raise
    except Exception as e:
        return{"error":f"服务器开小差了：{str(e)}"}
class UserUpdate(BaseModel):
    age:int
@app.put("/update_user/{user_id}")
def update_user(user_id:int,user:UserUpdate):
    try:
        conn=get_db()
        cursor = conn.cursor()
        cursor.execute("UPDATE user_info SET age = ? WHERE id = ?",(user.age,user_id,))
        conn.commit()
        if cursor.rowcount==0:
            conn.close()
            raise HTTPException(status_code=404,detail="用户不存在")
        conn.close()
        return{"msg":f"用户{user_id}的年龄已经更新为{user.age}"}
    except HTTPException:
        raise
    except Exception as e:
        return{"error":f"服务器开小差了：{str(e)}"}

@app.get("/users")
def get_users():
    try:
        conn=get_db()
        cursor=conn.cursor()
        cursor.execute("SELECT id,name,age FROM user_info")
        rows=cursor.fetchall()
        conn.close()
        return{"usera":rows}
    except Exception as e:
        return{"error":f"服务器开小差了：{str(e)}"}   


# 4. 解决白屏的魔法代码（保持原样）
@app.get("/docs", include_in_schema=False)
async def custom_swagger_ui_html() -> HTMLResponse:
    return get_swagger_ui_html(
        openapi_url=app.openapi_url,
        title=app.title + " - Swagger UI",
        swagger_js_url="https://cdn.bootcdn.net/ajax/libs/swagger-ui/5.9.0/swagger-ui-bundle.js",
        swagger_css_url="https://cdn.bootcdn.net/ajax/libs/swagger-ui/5.9.0/swagger-ui.css",
    )