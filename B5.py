# Yêu cầu người dùng nhập vào một số nguyên dương
n = int(input("Nhap mot so nguyen duong: "))

# Chuyển số thành chuỗi để dễ so sánh
so_str = str(n)

# So sánh chuỗi gốc với chuỗi đảo ngược
if so_str == so_str[::-1]:
    print(f"{n} la so doi xung")
else:
    print(f"{n} khong phai la so doi xung")

