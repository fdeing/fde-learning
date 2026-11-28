import json
data = {
    "project": "FDE冲刺",
    "student": [
        {"name": "菲菲", "progress": "Day 8"},
        {"name": "张三", "progress": "Day 2"}
    ]
}
with open("my_data.json","w",encoding="utf-8")as f:
    json.dump(data,f,indent=4,ensure_ascii=False)
print("数据已存入my_data.json,在左侧双击打开看看长啥样!")
with open("my_data.json","r",encoding="utf-8")as  f:
    loaded_data=json.load(f)
print("项目名字是：",loaded_data["project"])
print("第一个学生的名字是：",loaded_data["student"][0]["name"])