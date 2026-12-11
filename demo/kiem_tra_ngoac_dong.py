def check(text: str):
    pairs = {"]":"[","}":"{",")":"("}
    stack = []

    for ch in text:
        if ch in "([{":
            stack.append(ch)
        elif ch in ")]}":
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack


bieu_thuc = "{(2+1)=[3+2]} + {2+3}+[4]"

if check(bieu_thuc):
    print(f"{bieu_thuc} có đủ ngoặc mở và ngoặc đóng")
else:
    print(f"{bieu_thuc} không đủ ngoặc mở hoặc ngoặc đóng")