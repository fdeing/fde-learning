dirty_data = [
    "张三,18,北京",       
    "李四,20,上海",       
    "坏数据没有逗号",      
    "王五,abc,深圳",       
    "赵六,22,广州"        
]
print("开始清洗客户数据...")
for line in dirty_data:
    try:
        parts=line.split(",")
        name=parts[0]
        age=int(parts[1])
        city=parts[2]
        print(f"成功解析:{name}今年{age}岁,来自{city}")
    except:
        print(f"发现脏数据无法解析，已自动跳过：'{line}'")
print("数据清洗完毕！")
