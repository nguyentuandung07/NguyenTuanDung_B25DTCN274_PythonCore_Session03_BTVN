arr = input("Nhập Mảng: ").split()

result = []
for n in arr:
    if int(n) >= 10:
        result.append(n)
if len(result) > 0:
    print(" ".join(result))
else:
    print("Không có số nào lớn hơn 10")
