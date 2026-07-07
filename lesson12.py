# 把通讯录用 class 包起来，代码干净多了

class ContactManager:
    def __init__(self):
        self.contacts = {}

    def add(self, name, phone):
        if name in self.contacts:
            print(f"{name} 已存在")
            return False
        self.contacts[name] = phone
        print(f"{name} 添加成功")
        return True

    def list_all(self):
        if not self.contacts:
            print("通讯录为空")
        for name, phone in self.contacts.items():
            print(f"{name}: {phone}")

    def remove(self, name):
        if name in self.contacts:
            del self.contacts[name]
            print(f"{name} 已删除")
            return True
        else:
            print(f"{name} 不存在")
            return False

    def search(self, name):
        if name in self.contacts:
            print(f"{name} 的电话是 {self.contacts[name]}")
            return self.contacts[name]
        else:
            print(f"{name} 未找到")
            return None

    def update(self, name, new_phone):
        if name in self.contacts:
            self.contacts[name] = new_phone
            print(f"{name} 的电话已更新为 {new_phone}")
            return True
        else:
            print(f"{name} 不存在，无法更新")
            return False

cm = ContactManager()
cm.add("忆昔", "13800001111")
cm.add("蝶宝", "13900002222")
cm.add("忆昔", "13800001111")
cm.list_all()
cm.remove("忆昔")
cm.list_all()
cm.remove("桃子")
cm.search("蝶宝")
cm.search("桃子")
cm.update("蝶宝", "13900003333")
cm.list_all()
cm.update("桃子", "13900004444")
cm.list_all()

while True:
    print("1. 添加联系人")
    print("2. 删除联系人")
    print("3. 查找联系人")
    print("4. 修改联系人")
    print("5. 列出全部")
    print("6. 退出")
    choice = int(input("请输入您的选择："))
    if choice == 1:
        name = input("请输入联系人姓名：")
        phone = input("请输入联系人电话：")
        cm.add(name, phone)
    elif choice == 2:
        name = input("请输入要删除的联系人姓名：")
        cm.remove(name)
    elif choice == 3:
        name = input("请输入要查找的联系人姓名：")
        cm.search(name)
    elif choice == 4:
        name = input("请输入要修改的联系人姓名：")
        new_phone = input("请输入新的电话：")
        cm.update(name, new_phone)
    elif choice == 5:
        cm.list_all()
    elif choice == 6:
        break
    else:
        print("无效的选择，请重新输入")
