import requests
import datetime

print("正在向时间服务器发送请求...")

# 方案一：尝试请求国外的公共时间 API
url_1 = "http://worldtimeapi.org/api/timezone/Asia/Shanghai"

try:
    response = requests.get(url_1, timeout=3) # 设置3秒超时，防止卡死
    if response.status_code == 200:
        data = response.json()
        print("⏰ [国外接口] 现在是：", data["datetime"])
    else:
        raise Exception("接口状态码异常")
except Exception:
    print("⚠️ 国外接口连不上，正在切换国内接口...")
    
    # 方案二：备用方案，请求国内的接口（返回时间戳）
    url_2 = "http://api.m.taobao.com/rest/api3.do?api=mtop.common.getTimestamp"
    try:
        response = requests.get(url_2, timeout=3)
        data = response.json()
        # 淘宝返回的是毫秒级时间戳，需要转换一下
        timestamp = int(data["data"]["t"]) / 1000
        # 转换成人类能看懂的时间
        current_time = datetime.datetime.fromtimestamp(timestamp)
        print("⏰ [国内接口] 现在是：", current_time)
    except Exception as e:
        print("❌ 糟糕，网络彻底连不上了。报错信息：", e)

# 顺便复习一下，无论网络通不通，电脑本地的时间永远是可以拿到的
print("💻 [你的电脑本地时间] 现在是：", datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))