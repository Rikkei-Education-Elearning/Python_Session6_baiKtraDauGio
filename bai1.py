stock = int(input ("Nhập số lượng hàng tồn kho: "))
if stock >= 50:
    print("Hàng đầy kho")
elif stock >= 10 and stock < 50:
    print("Mức an toàn")
elif stock < 10:
    print("Sắp hết hàng, cần báo cáo nhập thêm")
    

    