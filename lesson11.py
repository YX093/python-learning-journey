# 第一次写 class，比想象中简单

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"大家好，我叫{self.name}，今年{self.age}岁")

    def have_birthday(self):
        self.age += 1
        print(f"{self.name}过生日啦！，现在{self.age}岁了")

    def study(self, subject):
        print(f"{self.name}正在学习{subject}")

s1 = Student("忆昔", 22)
s2 = Student("蝶宝", 18)

print(f"我叫{s1.name}，今年{s1.age}岁")
print(f"我叫{s2.name}，今年{s2.age}岁")

s1.introduce()
s2.introduce()

s2.have_birthday()
s2.introduce()

s1.study("Python")
s2.study("花环编织")

# 从零写一个 Dog 类
class Dog:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed
        self.age = 0

    def bark(self):
        print(f"{self.name}汪汪叫！")

    def have_birthday(self):
        self.age += 1

    def rename(self, new_name):
        self.name = new_name

dog1 = Dog("旺财", "金毛")

dog1.bark()
dog1.have_birthday()
dog1.bark()
dog1.rename("富贵")
dog1.bark()
