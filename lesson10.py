# 综合练习，水果清理 + 来访登记 + 单词统计 + 通讯录

def clean_fruits(raw_str):
    items = raw_str.split(",")
    result = set()
    for item in items:
        cleaned = item.strip().lower()
        if cleaned:
            result.add(cleaned)
    return sorted(result)
input_str = input("请输入水果列表：(用逗号分隔)")
print(clean_fruits(input_str))

# 来访登记查询器
def load_visitors(filepath):
    records = {}
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                parts = line.split(",")
                if len(parts) < 2:
                    continue
                name = parts[0].strip()
                date = parts[1].strip()
                if name not in records:
                    records[name] = []
                records[name].append(date)
        return records
    except FileNotFoundError:
        print(f"文件不存在: {filepath}")
        return {}


data = load_visitors(r"D:\python_learning\study\visitors.txt")  # 调用函数，r"" 防止 \v 被当转义符

while True:                                         # 无限循环，让用户反复查询
    name = input("请输入姓名（输入 q 退出）: ").strip()  # 获取输入 + 顺便去空格
    if name == "q":                                 # 用户想退出？
        break                                       # 跳出 while 循环
    if name in data:                                # 字典里有这个人？
        dates = sorted(data[name])                  # 日期排序，看着整齐
        print(f"{name} 来访日期: {', '.join(dates)}")  # join 把列表串成 "2026-06-19, 2026-06-20, ..."
    else:                                           # 字典里查无此人
        print(f"{name} 没有来访记录")               # 友好提示。

# 单词频率统计
txt_input = input("请输入单词，中间用逗号隔开：")
words = txt_input.split(",")
word_dict = {}
for word in words:
    if word not in word_dict:
        word_dict[word] = 1
    else:
        word_dict[word] += 1
print(word_dict)
sorted_words = sorted(word_dict, key=word_dict.get, reverse=True)
print(sorted_words)
for word in sorted_words:
    print(f"{word} 出现了 {word_dict[word]} 次")

# 通讯录管理器
contacts = {}
while True:
    print("===== 通讯录管理器 =====")
    print("1. 查找联系人")
    print("2. 添加联系人")
    print("3. 删除联系人")
    print("4. 显示全部")
    print("5. 退出")
    choice = input("请输入您的选择(数字1-5之间)")
    if choice == "5":
        break
    elif choice == "1":
        name = input("请输入要查找的姓名：")
        if name in contacts:
            print(f"{name} 的手机号是：{contacts[name]}")
        else:
            print(f"{name} 查无此人")
    elif choice == "2":
        name = input("请输入姓名：")
        if name in contacts:
            print(f"{name} 已存在")
            continue
        phone = input("请输入手机号：")
        contacts[name] = phone
        print(f"{name} 添加成功")
    elif choice == "3":
        name = input("请输入要删除的姓名：")
        if name in contacts:
            contacts.pop(name)
            print(f"{name} 删除成功")
        else:
            print(f"{name} 查无此人")
    elif choice == "4":
        for name, phone in contacts.items():
            print(f"{name:10} {phone}")
    else:
        print("无效选择，请重新输入")

# 待续
