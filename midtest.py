
def is_even(n):
    return n % 2 == 0

def factorial(n):
    if n == 0 or n == 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

def reverse_string(s):
    return s[::-1]

def count_vowels(s):
    vowels = "aeiouAEIOU"  # Tính cả nguyên âm hoa và thường
    count = 0
    for char in s:
        if char in vowels:
            count += 1
    return count

def sum_digits(n):
    total = 0
    while n > 0:
        total += n % 10  # Lấy chữ số hàng đơn vị
        n //= 10  # Bỏ chữ số hàng đơn vị đã lấy
    return total

def main():
    while True:
        print("\n--- MENU CHƯƠNG TRÌNH ---")
        print("1. Kiểm tra số chẵn/lẻ")
        print("2. Tính giai thừa của một số nguyên dương")
        print("3. Đảo ngược chuỗi")
        print("4. Đếm số nguyên âm trong chuỗi")
        print("5. Tính tổng các chữ số của một số nguyên dương")
        print("0. Thoát chương trình")
        print("-------------------------")

        try:
            choice = int(input("Nhập lựa chọn của bạn (0-5): "))
        except ValueError:
            print("Vui lòng nhập một số nguyên hợp lệ!")
            continue

        if choice == 1:
            try:
                num = int(input("Nhập vào một số nguyên: "))
                if is_even(num):
                    print(f"Kết quả: {num} là Số chẵn")
                else:
                    print(f"Kết quả: {num} là Số lẻ")
            except ValueError:
                print("Lỗi: Vui lòng nhập đúng số nguyên!")

        elif choice == 2:
            try:
                num = int(input("Nhập vào một số nguyên dương: "))
                if num < 0:
                    print("Lỗi: Giai thừa chỉ tính cho số nguyên dương (>= 0)!")
                else:
                    print(f"Kết quả: {num}! = {factorial(num)}")
            except ValueError:
                print("Lỗi: Vui lòng nhập đúng số nguyên!")

        elif choice == 3:
            string = input("Nhập vào một chuỗi: ")
            print(f"Chuỗi đảo ngược: {reverse_string(string)}")

        elif choice == 4:
            string = input("Nhập vào một chuỗi: ")
            print(f"Số lượng nguyên âm trong chuỗi: {count_vowels(string)}")

        elif choice == 5:
            try:
                num = int(input("Nhập vào một số nguyên dương: "))
                if num < 0:
                    print("Lỗi: Vui lòng nhập số nguyên dương!")
                else:
                    print(
                        f"Tổng các chữ số của {num} là: {sum_digits(num)}"
                    )
            except ValueError:
                print("Lỗi: Vui lòng nhập đúng số nguyên!")

        elif choice == 0:
            print("Cảm ơn bạn đã sử dụng chương trình. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ! Vui lòng chọn từ 0 đến 5.")

if __name__ == "__main__":
    main()