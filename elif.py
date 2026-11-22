height_str=input("请输入你的身高")
height=int(height_str)
if height<120:
    print("免门票进场")
elif height<=150:
    print("购买半价票进场")
else :
    print("购买成人票入场")
    