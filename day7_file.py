with open ("custorm_data.txt","w",encoding="utf-8")as f:
    f.write("张三,18,北京/n")
    f.write("李四,20,上海/n")
print("写入成功")
with open ("custorm_data.txt","r",encoding="utf-8")as f:
    lines=f.readlines()
    for line in lines:
        print("读到一行数据：",line)