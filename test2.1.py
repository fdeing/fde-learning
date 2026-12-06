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
print(check_sum("50","60"))