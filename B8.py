# Yêu cầu người dùng nhập vào 3 số nguyên đại diện cho 3 cạnh của tam giác
a = int(input("Nhap canh a: "))
b = int(input("Nhap canh b: "))
c = int(input("Nhap canh c: "))

# Kiểm tra điều kiện để 3 cạnh tạo thành một tam giác
# Tổng 2 cạnh bất kỳ phải lớn hơn cạnh còn lại
if a + b > c and a + c > b and b + c > a:
    print("La 3 canh tam giac")
else:
    print("Khong phai 3 canh tam giac")

