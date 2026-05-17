n = int(input("Nhập số lượng phần tử của mảng: "))
if n < 0:
    print("Số lượng phần tử không được nhỏ hơn 0")
elif n == 0:
    print("Mảng không có phần tử nào")
else:
    arr = []
    for i in range(n):
        value = int(input(f"Nhập phần tử thứ {i + 1}: "))
        arr.append(value)
    
    max1 = float('-inf')
    max2 = float('-inf')
    
    for num in arr:
        if num > max1:
            max2 = max1
            max1 = num 
        elif num > max2 and num != max1:
            max2 = num 
    
    if max2 == float('-inf'):
        print("Không có số lớn thứ hai trong mảng")
    else:
        print("Số lớn thứ hai trong mảng là:", max2)
    
