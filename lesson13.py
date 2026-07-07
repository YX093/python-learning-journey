class Animal:
    def __init__(self, name):
        self.name = name

    def make_sound(self):
        print("某种叫声")

class Dog(Animal):
    def __init__(self, name):
        super().__init__(name)

    def make_sound(self):
        print("汪汪叫")

class Cat(Animal):
    def __init__(self, name):
        super().__init__(name)

    def make_sound(self):
        print("喵喵叫")
        
c1 = Cat("咪咪")
c1.make_sound() 
        
d1 = Dog("旺财")
d1.make_sound()

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def role(self):
        print("我是普通人")

    def introduce(self):
        print(f"大家好，我叫{self.name}，今年{self.age}岁")

class Student(Person):
    def __init__(self, name, age, school):
        super().__init__(name, age)
        self.school = school
    
    def role(self):
        super().role()
        print("也是学生")

    def introduce(self):   
        super().introduce()
        print(f"我在{self.school}学习")

cc = Person("芷曦", 18)
cc = Student(cc.name, 18, "清华大学")
cc.introduce()

class Monitor(Student):
    def __init__(self, name, age, school, class_name):
        super().__init__(name, age, school)
        self.class_name = class_name

    def role(self):
        super().role()
        print("还是班长")

    def introduce(self):
        super().introduce()
        print(f"我是{self.class_name}班的班长")  

cc = Monitor(cc.name, 18, "清华大学", "1班")
cc.introduce()
cc.role()


class Device:
    def __init__(self, brand):
        self.brand = brand
    
    def info(self):
        print(f"品牌是{self.brand}")

class Phone(Device):
    def __init__(self, brand,number):
        super().__init__(brand)
        self.number = number
    
    def info(self):
        super().info()
        print(f"号码：{self.number}")

class SmartPhone(Phone):
    def __init__(self, brand,number,os):
        super().__init__(brand,number)
        self.os = os
    def info(self):
        super().info()
        print(f"操作系统：{self.os}")   

phone = SmartPhone("Apple","1234567890","iOS")
phone.info()
