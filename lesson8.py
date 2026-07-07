# 第一次 import 自己写的模块，calculator.py！

import math as m
while True:
    user_input = input("请输入一个数字：（输入 q 退出）")
    if user_input == "q":          # 先检查要不要退出
          print("再见~")
          break
    try:
        number = float(user_input)
    except ValueError:
        print("请输入正确的数字！")
    else:
        if number < 0:
            print("负数没有平方根！")
        else:
            print(f"{number} 的平方根是 {m.sqrt(number)}")
            break

from calculator import add, multiply
while True:
    try:
        a = float(input("请输入第一个数字："))
        b = float(input("请输入第二个数字："))
    except ValueError:
        print("请输入正确的数字！")
    else:
        print(add(a,b))
        print(multiply(a,b))
        break
