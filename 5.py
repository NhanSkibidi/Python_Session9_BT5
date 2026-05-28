order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]
while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Cập nhật danh sách đơn hàng")
    print("3. Thống kê đơn hàng theo trạng thái")
    print("4. Thoát chương trình")
    print("==================================================")
    try:
        choice = int(input("Chọn chức năng (1-4): "))
    except ValueError:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue
    match choice:
        case 1:
            if order_list:
                print("\nDanh sách đơn hàng hiện tại:")
                #enumerate để sinh số thứ tự tự động bắt đầu từ 1
                for i, order in enumerate(order_list, start=1):
                    print(f"{i}. {order}")
            else:
                print("\nDanh sách đơn hàng hiện đang trống.")
        case 2:
            while True:
                print("\n----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----")
                print("1. Thêm đơn hàng mới")
                print("2. Sửa đơn hàng theo vị trí")
                print("3. Xóa đơn hàng theo vị trí")
                print("4. Quay lại menu chính")
                print("-----------------------------")
                try:
                    sub_choice = int(input("Chọn chức năng (1-4): "))
                except ValueError:
                    print("Lựa chọn không hợp lệ!")
                    continue

                match sub_choice:
                    # Thêm đơn hàng mới
                    case 1:
                        code = input("Nhập mã đơn hàng: ")
                        status = input("Nhập trạng thái đơn hàng: ")
                        
                        clean_code = code.strip().upper()
                        clean_status = status.strip().upper()
                        
                        new_order = f"{clean_code} - {clean_status}"
                        order_list.append(new_order)
                        print("Đã thêm đơn hàng mới thành công.")
                    case 2:
                        try:
                            pos = int(input("Nhập vị trí cần sửa: "))
                        except ValueError:
                            print("Vị trí không hợp lệ!")
                            continue
                        
                        #Kiểm tra vị trí người dùng nhập có tồn tại trong list không
                        if 1 <= pos <= len(order_list):
                            new_code = input("Nhập mã đơn hàng mới: ")
                            new_status = input("Nhập trạng thái mới: ")
                        
                            clean_code = new_code.strip().upper()
                            clean_status = new_status.strip().upper()
                            
                            # Cập nhật phần tử thông qua index (Người dùng nhập từ 1 nên index = pos - 1)
                            order_list[pos - 1] = f"{clean_code} - {clean_status}"
                            print("Đã cập nhật đơn hàng thành công.")
                        else:
                            print("Không tồn tại đơn hàng ở vị trí này!")
                    #Xóa đơn hàng theo vị trí
                    case 3:
                        try:
                            pos = int(input("Nhập vị trí cần xóa: "))
                        except ValueError:
                            print("Vị trí không hợp lệ!")
                            continue
                        # Bẫy 2: Kiểm tra tính hợp lệ của vị trí trước khi xóa
                        if 1 <= pos <= len(order_list):
                            # Hàm pop() giúp xóa phần tử theo index và trả về giá trị vừa bị xóa
                            removed_order = order_list.pop(pos - 1)
                            print(f"Đã xóa đơn hàng thành công: {removed_order}")
                        else:
                            print("Không tồn tại đơn hàng ở vị trí này!")

                    # 2.4. Quay lại menu chính
                    case 4:
                        break  # Thoát khỏi vòng lặp của menu phụ để về menu chính
                    
                    case _:
                        print("Lựa chọn không hợp lệ!")
        case 3:
            print("\n===== THỐNG KÊ ĐƠN HÀNG =====")
            # Khởi tạo sẵn các biến đếm độc lập bằng 0 (Giải quyết tốt Bẫy 5 khi list rỗng)
            pending = 0
            delivering = 0
            completed = 0
            cancelled = 0
            others = 0 # Gom các đơn hàng bị gõ sai trạng thái chuẩn
            
            # Duyệt qua từng phần tử trong order_list để bóc tách dữ liệu
            for order in order_list:
                # Kiểm tra chuỗi có chứa ký tự ngăn cách " - " không để bảo vệ cấu trúc code
                if " - " in order:
                    # Dùng rsplit cắt 1 lần duy nhất tính từ bên phải sang
                    _, status = order.rsplit(" - ", 1)
                    clean_status = status.strip().upper()
                    
                    # Tiến hành cấu trúc rẽ nhánh để cộng dồn số lượng
                    if clean_status == "PENDING":
                        pending += 1
                    elif clean_status == "DELIVERING":
                        delivering += 1
                    elif clean_status == "COMPLETED":
                        completed += 1
                    elif clean_status == "CANCELLED":
                        cancelled += 1
                    else:
                        others += 1
                else:
                    others += 1 # Trường hợp chuỗi đơn hàng lỗi định dạng dữ liệu
            print(f"PENDING: {pending}")
            print(f"DELIVERING: {delivering}")
            print(f"COMPLETED: {completed}")
            print(f"CANCELLED: {cancelled}")
            if others > 0:
                print(f"OTHERS (Sai định dạng): {others}")
            print("Tổng số đơn hàng:", len(order_list))
        case 4:
            print("\nThoát chương trình!")
            break 
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")