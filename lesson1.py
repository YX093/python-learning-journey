# 第一个 Python 脚本，瞎写的

my_name = "忆昔"
my_age = 22
print(f"我叫{my_name}，我今年{my_age}岁")

user_name = input("请输入你的姓名：")
user_age = input("请输入你的年龄：")
print(f"你好，{user_name}！你今年{user_age}岁")

age_number = int(user_age)
birth_year = 2026 - age_number
print(f"你大概出生于{birth_year}年")

if age_number < 18:
    print("你还未成年")
elif age_number >= 18 and age_number <= 60:
    print("你已经成年了") 
else:
    print("您是长者")

weather = input("今天的天气是：(请输入下雨、晴天、阴天、多云中的一个)")
if weather == "下雨":
    print("带伞")
elif weather == "阴天" or weather == "多云":
    print("带伞（以防万一）")
elif weather == "晴天":
    print("不带伞")
else:
    print("未知天气建议带伞")

n = int(input("请输入一个数字："))
for i in range(1,11):
    print(f"{n} x {i} = {n * i}")