# try except 真好用，再也不用怕用户乱输入了

while True:
    try:
        age = int(input("请输入你的年龄："))
        print(f"你的出生年份是 {2026 - age}")
        break
    except ValueError:
        print("请输入正确的数字！")
    except Exception:
        print("未知错误！")

def read_number_from_file(filename):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            return int(f.read())
    except FileNotFoundError:
        print(f"文件 {filename} 不存在")
        return None
    except ValueError:
        print("文件内容不是数字")
        return None
print(read_number_from_file("data.txt"))