tong_tien = int(input("Nhap tong so tien hoa don: "))

if tong_tien >= 500000:
    giam_gia = tong_tien * 0.10
else:
    giam_gia = 0


so_tien_phai_tra = tong_tien - giam_gia

print("So tien giam gia:", giam_gia, "VND")
print("So tien khach phai tra:", so_tien_phai_tra, "VND")