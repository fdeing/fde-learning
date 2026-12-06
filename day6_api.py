import requests
import os
from dotenv import load_dotenv
load_dotenv()
API_KEY=os.getenv("DEEPSEEK_KEY").strip()

# 接口地址
url = "https://api.deepseek.com/chat/completions"

# 准备发送的数据包（注意里面所有的标点符号）
payload = {
    "model": "deepseek-chat",
    "messages": [
        {"role": "system", "content": "你是一个资深的FDE开发工程师，说话要专业"},
        {"role": "user", "content": "请用一句话告诉我，什么是python函数？"}
    ]
}

# 准备请求头（注意：这段代码必须在 requests.post 之前！）
headers = {
    "Content-Type": "application/json", 
    "Authorization": f"Bearer {API_KEY}" 
}

# 发送请求
response = requests.post(url, headers=headers, json=payload)

# 检查结果并打印
if response.status_code == 200:
    result = response.json()
    answer = result["choices"][0]["message"]["content"]
    print("🤖 大模型回答：", answer)
else:
    print("请求失败，错误代码：", response.status_code)
    print(response.text)