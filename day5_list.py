fruits=["苹果","香蕉","橘子","西瓜"]
print(fruits)
print(fruits[0])
print(fruits[-1])
fruits.append("葡萄")
print(fruits)
fruits[1]="大香蕉"
print(fruits)
fruits.remove("橘子")
print(fruits)
for f in fruits:
    print("我喜欢吃：",f)