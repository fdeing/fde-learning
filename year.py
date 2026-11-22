year=int(input("请输入一个年份"))
a=year%4
b=year%100
c=year%400
if (a==0 and b!=0)or(c==0):
    print("该年是润年")   
else:
    print("该年不是润年")
    