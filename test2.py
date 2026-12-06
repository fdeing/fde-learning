def check_sum(a,b):
    try:
        num_b=int(b)
        num_a=int(a)
        if num_a+num_b>100:
            return num_a*num_b
        else:
            return num_a+num_b
    except:
        return("输出的不是数字！")
input_a=input("输入第一个数字:")
input_b=input("输入第二个数字:")
result=check_sum(input_a,input_b)
print("结果:",result)