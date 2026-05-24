"""Khởi tạo order_list = ["GE001", "GE002", "GE003"]

BẮT ĐẦU VÒNG LẶP VÔ HẠN
    In Menu hệ thống (1. Hiển thị, 2. Thêm, 3. Xóa, 4. Thoát)
    Nhập user_choice từ bàn phím

    NẾU user_choice == "1":
        NẾU order_list rỗng:
            In "Danh sách đơn hàng hiện đang trống."
        NGƯỢC LẠI:
            In "Danh sách đơn hàng hiện tại:"
            DUYỆT QUA TỪNG phần tử trong order_list với số thứ tự i:
                In i. Mã_đơn_hàng

    NẾU user_choice == "2":
        Nhập new_order
        Chuẩn hóa new_order = new_order.strip().upper()
        NẾU new_order rỗng:
            In "Mã đơn hàng không được để trống!"
        NGƯỢC LẠI:
            Thêm new_order vào order_list
            In "Thêm đơn hàng thành công."

    NẾU user_choice == "3":
        Nhập cancel_order
        Chuẩn hóa cancel_order = cancel_order.strip().upper()
        NẾU cancel_order có trong order_list:
            Xóa cancel_order khỏi order_list
            In "Xóa đơn hàng thành công."
        NGƯỢC LẠI:
            In "Không tìm thấy mã đơn hàng cần xóa!"

    NẾU user_choice == "4":
        In "Thoát chương trình."
        DỪNG VÒNG LẶP

    NGƯỢC LẠI (Lựa chọn sai):
        In "Lựa chọn không hợp lệ, vui lòng nhập lại!"
KẾT THÚC VÒNG LẶP"""


order_list = ["GE001", "GE002", "GE003"]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Thêm đơn hàng mới")
    print("3. Xóa đơn hàng theo mã")
    print("4. Thoát chương trình")
    print("==================================================")
    
    user_choice = input("Nhập lựa chọn của bạn (1-4): ").strip()
    
    if user_choice == "1":
        print("\n--- KẾT QUẢ KIỂM TRA ĐƠN HÀNG ---")
        if not order_list:  
            print("Danh sách đơn hàng hiện đang trống.")
        else:
            print("Danh sách đơn hàng hiện tại:")
            for index, order_code in enumerate(order_list, start=1):
                print(f"{index}. {order_code}")
                
    elif user_choice == "2":
        raw_input = input("\nNhập mã đơn hàng mới: ")
        new_order = raw_input.strip().upper()
        
        if new_order == "":
            print("Lỗi: Mã đơn hàng không được để trống!")
        else:
            order_list.append(new_order)
            print(f"Thành công: Đã thêm đơn hàng '{new_order}' vào hệ thống.")
            
    elif user_choice == "3":
        raw_input = input("\nNhập mã đơn hàng cần xóa: ")
        cancel_order = raw_input.strip().upper()
        
        if cancel_order in order_list:
            order_list.remove(cancel_order)
            print(f"Thành công: Đã xóa đơn hàng '{cancel_order}' khỏi hệ thống.")
        else:
            print("Không tìm thấy mã đơn hàng cần xóa!")
            
    elif user_choice == "4":
        print("\nThoát chương trình.")
        break  
    else:
        print("\nLựa chọn không hợp lệ, vui lòng nhập lại!")