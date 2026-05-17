def is_prime(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    return True


def input_array():
    try:
        n = int(input("Nhập số phần tử cần nhập: "))
        if n <= 0:
            print("Số phần tử phải lớn hơn 0!")
            return []
        
        arr = []
        for i in range(n):
            try:
                value = int(input(f"Nhập phần tử thứ {i+1}: "))
                arr.append(value)
            except ValueError:
                print("Vui lòng nhập một số nguyên!")
                i -= 1
        return arr
    except ValueError:
        print("Vui lòng nhập một số nguyên!")
        return []


def display_array(arr):
    if not arr:
        print("Mảng trống! Vui lòng nhập dữ liệu trước.")
        return
    print("Các phần tử trong mảng:", arr)


def display_even_sum(arr):
    if not arr:
        print("Mảng trống! Vui lòng nhập dữ liệu trước.")
        return
    
    even_numbers = [x for x in arr if x % 2 == 0]
    if even_numbers:
        print("Các phần tử chẵn:", even_numbers)
        print(f"Tổng các phần tử chẵn: {sum(even_numbers)}")
    else:
        print("Không có phần tử chẵn trong mảng!")


def display_max_min(arr):
    if not arr:
        print("Mảng trống! Vui lòng nhập dữ liệu trước.")
        return
    
    print(f"Giá trị lớn nhất: {max(arr)}")
    print(f"Giá trị nhỏ nhất: {min(arr)}")


def display_primes_sum(arr):
    if not arr:
        print("Mảng trống! Vui lòng nhập dữ liệu trước.")
        return
    
    primes = [x for x in arr if is_prime(x)]
    if primes:
        print("Các số nguyên tố:", primes)
        print(f"Tổng các số nguyên tố: {sum(primes)}")
    else:
        print("Không có số nguyên tố trong mảng!")


def count_element(arr):
    if not arr:
        print("Mảng trống! Vui lòng nhập dữ liệu trước.")
        return
    
    try:
        num = int(input("Nhập số cần thống kê: "))
        count = arr.count(num)
        print(f"Số {num} xuất hiện {count} lần trong mảng")
    except ValueError:
        print("Vui lòng nhập một số nguyên!")


def insert_element(arr):
    if not arr:
        print("Mảng trống! Vui lòng nhập dữ liệu trước.")
        return
    
    try:
        value = int(input("Nhập giá trị phần tử cần thêm: "))
        position = int(input(f"Nhập vị trí cần thêm (0-{len(arr)}): "))
        
        if 0 <= position <= len(arr):
            arr.insert(position, value)
            print(f"Đã thêm {value} vào vị trí {position}")
            print("Mảng sau khi thêm:", arr)
        else:
            print(f"Vị trí không hợp lệ! Vui lòng nhập từ 0 đến {len(arr)}")
    except ValueError:
        print("Vui lòng nhập số nguyên!")


def display_menu():
    print(
        "\n================== MENU ===================\n"
        "1. Nhập số phần tử cần nhập và giá trị các phần tử\n"
        "2. In ra giá trị các phần tử đang quản lý\n"
        "3. In ra giá trị các phần tử chẵn và tính tổng\n"
        "4. In ra giá trị lớn nhất và nhỏ nhất trong mảng\n"
        "5. In ra các phần tử là số nguyên tố trong mảng và tính tổng\n"
        "6. Nhập vào một số và thống kê trong mảng có bao nhiêu phần tử đó\n"
        "7. Thêm một phần tử vào vị trí chỉ định\n"
        "8. Thoát\n"
        "============================================"
    )


def main():
    arr = []
    
    while True:
        display_menu()
        try:
            choice = input("Lựa chọn của bạn: ").strip()
            
            if choice == "1":
                arr = input_array()
            elif choice == "2":
                display_array(arr)
            elif choice == "3":
                display_even_sum(arr)
            elif choice == "4":
                display_max_min(arr)
            elif choice == "5":
                display_primes_sum(arr)
            elif choice == "6":
                count_element(arr)
            elif choice == "7":
                insert_element(arr)
            elif choice == "8":
                print("Chương trình kết thúc. Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ! Vui lòng chọn từ 1-8.")
        except KeyboardInterrupt:
            print("\nChương trình bị dừng. Tạm biệt!")
            break
        except Exception as e:
            print(f"Lỗi: {e}")


if __name__ == "__main__":
    main()
