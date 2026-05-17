def is_fibonacci(arr):
    if len(arr) == 0:
        return False
    elif len(arr) == 1:
        return arr[0] == 0
    elif len(arr) == 2:
        return arr[0] == 0 and arr[1] == 1

    for i in range(2, len(arr)):
        if arr[i] != arr[i-1] + arr[i-2]:
            return False
    return True


n = int(input("Nhập số lượng phần tử của mảng: "))
if n < 0:
    print("Số lượng phần tử không được nhỏ hơn 0")
else:
    arr = []
    for i in range(n):
        num = int(input(f"Nhập phần tử thứ {i+1}: "))
        arr.append(num)

    print(arr)
    if is_fibonacci(arr):
        print("Là dãy số fibonacci")
    else:
        print("Không phải dãy số fibonacci")

    