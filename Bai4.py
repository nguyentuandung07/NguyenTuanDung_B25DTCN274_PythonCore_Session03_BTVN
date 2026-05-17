n = int(input("Nhập số phần tử của mảng: "))
arr = []
for i in range(n):
    element = input(f"Nhập phần tử thứ {i + 1}: ")
    arr.append(element)

count = 0
for char in arr:
    if char.isdigit():
        count += 1

if count > 0:
    print(f"Số ký tự số trong mảng: {count}")
else:
    print("Không có ký tự số")

