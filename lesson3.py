# 学了 while 和字典

number = int(input("请输入一个数字"))
count = 0
while number != 0:
    count += 1
    number = int(input("请输入一个数字"))
print(f"输入了{count}个数字")

fruits = {"苹果":"apple","桃子":"peach","草莓":"strawberry"}
input_fruit = input("请输入水果的中文名：")
if input_fruit in fruits:
    print(f"你输入的{input_fruit}的英文是{fruits[input_fruit]}")
else:
    print("没找到这个水果")
