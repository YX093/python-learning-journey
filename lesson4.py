# 终于搞懂了 return 和 print 的区别

def greet(name):
    return f"你好,{name}，欢迎来到奥赫玛！"

result = greet("阁下")
print(result)

def is_adult(age):
    if age >= 18:
        return True
    else:
        return False

result = is_adult(22)
print(result)

def calculate_birth_year(age,current_year=2026):
    return current_year - age

age = int(input("请输入你的年龄："))
answer = input("请输入当前年份：(回车默认2026))")
if answer == "":
    print(calculate_birth_year(age))
else:
    print(calculate_birth_year(age,int(answer)))
