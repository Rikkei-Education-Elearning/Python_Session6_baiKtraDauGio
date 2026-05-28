total_failed_package = 0
is_True = 1
while is_True:
    user_input = int(input("Nhập số lượng hàng lỗi mỗi quầy: "))
    if user_input == -1:
        is_True = 0
    else:
        total_failed_package += user_input
        
print(f"tổng số hàng lỗi thu hồi trong ngày là {total_failed_package}")
