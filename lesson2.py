fruits = ["葡萄","桃子","草莓","哈密瓜","芒果"]
print(fruits)
print(fruits[0])
print(fruits[-1])
print(f"有{len(fruits)}个水果")
fruits.append("西瓜")
fruits.insert(1,"苹果")
fruits.remove("哈密瓜")
print(fruits)
for fruit in fruits:
    print(fruit)

for i in range(len(fruits)):
    print(f"{i+1} = {fruits[i]}")

shopping = []
for i in range(3):
    item = input(f"请输入你想买的第{i+1}样东西：")
    shopping.append(item)
for item in shopping:
    print(item)
if "可乐" in shopping:
    print("少喝碳酸饮料!")

