n = int(input("Nhập số phần tử của mảng: "))
if n < 0:
    print("Số lượng phần tử không hợp lệ")
else:
    arr = []
    print(f"Nhập {n} phần tử cho mảng:")
    for i in range(n):
        element = float(input(f"Phần tử {i + 1}: "))
        arr.append(element)
    if len(arr) == 0:
        print("Mảng không có phần tử")
    else:
        count_negative = sum(1 for x in arr if x < 0)
        print(f"Số lượng số nguyên âm trong mảng: {count_negative}")
    

