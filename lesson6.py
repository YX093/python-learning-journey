# 用 with open 比手动 close 省心多了

line = input("你最喜欢谁？")
with open("castorice.txt", "a", encoding="utf-8") as f:
    f.write(line + "\n")
print("日记已保存～")
with open("castorice.txt", "r", encoding="utf-8") as f:
    content = f.read()
    print(content)
