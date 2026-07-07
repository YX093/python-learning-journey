# 字符串方法真好玩，就是老忘记接住返回值

hua = input("请输入一句话：")
hua = hua.strip().lower().replace(" ","-")
print(hua)

love = input("请输入你的爱好（用逗号分隔）：").split(",")
print("你的爱好有：")
for like in love:
    print(" " + like.strip())

def count_words(sentence):
    words = sentence.strip()
    words = words.split()
    return len(words)

print(count_words(input("请输入一句话:")))