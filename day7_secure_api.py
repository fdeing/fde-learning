import os
from dotenv import load_dotenv
load_dotenv()
API_KEY =os.getenv("DEEPSEEK_KEY")
if API_KEY:
    print("√成功读取key,前五位是：",API_KEY[:5]+"*****")
else:
    print("×没读到key,检查 .env 文件名是不是建错了 。env.txt")


