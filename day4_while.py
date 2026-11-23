import random
secret_number=random.randint(1,10)
guess=0
print("我已经想好1到10之间的数字,你猜猜看？")
while guess!=secret_number:
    guess=int (input("请输入你猜的数字"))
    if guess < secret_number:
        print("太小了，再大一点！")
    elif guess>secret_number:
        print("太大了，再小一点")
print("恭喜你！猜对啦！这个数字就是",secret_number) 