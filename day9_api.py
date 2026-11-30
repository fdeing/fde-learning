from fastapi import FastAPI
from fastapi.openapi.docs import get_swagger_ui_html
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

# 2. 先创建 app 实例（注册公司）
app = FastAPI(docs_url=None)

# 3. 定义我们要接收的数据“模板”
class UserInfo(BaseModel):
    name: str
    age: int

# 4. 开始写各种接口（这里 app 已经存在了，所以不会报错）
@app.get("/")
def read_root():
    return {"message": "欢迎来到fde!", "status": "success"}

@app.get("/hello/{name}")
def say_hello(name: str):
    return {"msg": f"你好，{name}! 你在调用我写的api"}

@app.post("/create_user")
def create_user(user: UserInfo):
    return {
        "msg": f"成功接收到了 {user.name} 的信息",
        "is_adult": user.age >= 18
    }

# 5. 咱们用来解决白屏的魔法代码
@app.get("/docs", include_in_schema=False)
async def custom_swagger_ui_html() -> HTMLResponse:
    return get_swagger_ui_html(
        openapi_url=app.openapi_url,
        title=app.title + " - Swagger UI",
        swagger_js_url="https://cdn.bootcdn.net/ajax/libs/swagger-ui/5.9.0/swagger-ui-bundle.js",
        swagger_css_url="https://cdn.bootcdn.net/ajax/libs/swagger-ui/5.9.0/swagger-ui.css",
    )