
ton_kho = 100
while 1:
    export = int(input("nhập vào số lượng muốn xuất: "))
    if export < 0:
        print("Không được nhập số âm, vui lòng nhập lại")
    elif export > ton_kho:
        print("Kho không đủ hàng, vui lòng nhập lại")
    else:
        ton_kho -= export
        print("Xuất kho thành công")
        print(f"Số lượng tồn kho: {ton_kho}")

        break