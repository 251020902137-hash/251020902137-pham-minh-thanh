n = int(input("Nhập một số nguyên dương n: "))
tong = 0
for i in range(n + 1):
    tong += i
print(f"Tổng các số từ 0 đến {n} là: {tong}")