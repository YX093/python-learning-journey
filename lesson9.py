# 元组不能改，集合自动去重——两个都挺有用的

user_input = input("请输入水果名（逗号分隔）：")
items = user_input.split(",")
clean_items = []
for item in items:
    clean_items.append(item.strip())
unique_items = set(clean_items)
result = tuple(unique_items)
print(f"去重后共有 {len(result)} 种水果：{result}")

# 元组
fruits = ("芒果","草莓","蓝莓")
print(fruits[0])
print(fruits[-1])
print(fruits[:2])
try:
    fruits[0] = "西瓜"
except TypeError:
    print("元组不可修改，但我接住了！")
coords = (10, 20, 30)
x, y, z = coords
print(f"x={x}, y={y}, z={z}")
def calc(a, b):
    return (a + b, a - b, a * b)
sum_val, diff, prod = calc(8, 3)
print(f"和={sum_val}, 差={diff}, 积={prod}")

# 集合
tags = set()
tags.add("Python")
tags.add("新手")
tags.add("学习")
print("B1:", tags)

# B2 · 自动去重
nums = [1, 3, 5, 3, 7, 1, 9, 5]
print(f"B2 去重前: {nums} (长度 {len(nums)})")
print(f"    去重后: {set(nums)} (长度 {len(set(nums))})")

# 删除元素
tags.remove("新手")
tags.discard("不存在的标签")
print(tags)

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print(f"交集 a & b = {a & b}")   # {3, 4}
print(f"并集 a | b = {a | b}")   # {1, 2, 3, 4, 5, 6}
print(f"差集 a - b = {a - b}")   # {1, 2}
print(f"差集 b - a = {b - a}")   # {5, 6}

def parse_hobbies(user_input):
    items = user_input.split(",")
    return {item.strip() for item in items if item.strip()}

def compare(set1, set2):
    common = set1 & set2
    all_hobbies = set1 | set2
    only1 = set1 - set2
    only2 = set2 - set1
    return (common, all_hobbies, only1, only2)

raw1 = input("请输入第一个人爱好（逗号分隔）: ")
raw2 = input("请输入第二个人爱好（逗号分隔）: ")

hobbies1 = parse_hobbies(raw1)
hobbies2 = parse_hobbies(raw2)

common, all_hobbies, only1, only2 = compare(hobbies1, hobbies2)

print(f"\n✅ 共同爱好: {', '.join(sorted(common)) if common else '无'}")
print(f"🔵 第一个人独有: {', '.join(sorted(only1)) if only1 else '无'}")
print(f"🟢 第二个人独有: {', '.join(sorted(only2)) if only2 else '无'}")
print(f"📋 全部汇总: {', '.join(sorted(all_hobbies))}")
