# Nhập vào hai số nguyên a, b
a = int(input("Nhap so nguyen a: "))
b = int(input("Nhap so nguyen b: "))

# Hàm kiểm tra số nguyên tố
def la_so_nguyen_to(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

# Tìm và in ra tất cả số nguyên tố trong khoảng [a, b]
so_nguyen_to = []
for num in range(a, b + 1):
    if la_so_nguyen_to(num):
        so_nguyen_to.append(num)

# In kết quả
if so_nguyen_to:
    print(f"Cac so nguyen to trong khoang [{a}, {b}]:")
    for so in so_nguyen_to:
        print(so, end=" ")
    print()
else:
    print(f"Khong co so nguyen to nao trong khoang [{a}, {b}]")

