n = int(input("Nhập số phần tử của mảng: "))
if n < 0:
    print("Số lượng phần tử không được âm")
elif n == 0:
    print("Mảng không có phần tử")
else:
    arr = []
    for i in range(n):
        element = input(f"Nhập phần tử thứ {i+1}: ")
        arr.append(element)
    
    total = 0
    has_number = False
    
    for item in arr:
        if item.lstrip('-').isdigit():
            total += int(item)
            has_number = True
            
    if has_number:
        print(f"Tổng các phần tử là số: {total}")
    else:
        print("Không có phần tử nào là số")
