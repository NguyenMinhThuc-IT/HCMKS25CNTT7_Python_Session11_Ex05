product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5,
        "returned": 1,
        "discount": 0
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3,
        "returned": 0,
        "discount": 10
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7,
        "returned": 1,
        "discount": 15
    }
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ GIAO DỊCH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Xử lý đổi trả sản phẩm")
    print("4. Áp dụng giảm giá cho sản phẩm")
    print("5. Nhập thêm hàng vào kho cửa hàng")
    print("6. Thoát chương trình")
    print("====================================================")
    
    user_choice = input("> Nhập lựa chọn của bạn (1-6): ").strip()

    if user_choice == "1":
        print("\nDanh sách sản phẩm hiện tại:")
        if len(product_list) == 0:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            for i in range(len(product_list)):
                product = product_list[i]
                serial_number = i + 1
                
                if product["quantity"] == 0:
                    stock_status = "Hết hàng"
                elif product["quantity"] <= 5:
                    stock_status = "Sắp hết hàng"
                else:
                    stock_status = "Còn hàng"
                
                print(f"{serial_number}. Mã SP: {product['product_id']} | Tên: {product['product_name']} | "
                      f"Giá: {product['price']} | Tồn kho: {product['quantity']} | Đã bán: {product['sold']} | "
                      f"Đổi trả: {product['returned']} | Giảm giá: {product['discount']}% | Trạng thái: {stock_status}")

    elif user_choice == "2":
        print("\n--- BÁN SẢN PHẨM ---")
        raw_id = input("Nhập mã sản phẩm khách muốn mua: ")
        clean_id = raw_id.strip().upper()
        
        is_found = False
        for i in range(len(product_list)):
            if product_list[i]["product_id"] == clean_id:
                is_found = True
                raw_quantity = input("Nhập số lượng khách mua: ").strip()
                
                if not raw_quantity.isdigit() or int(raw_quantity) <= 0:
                    print("Số lượng mua không hợp lệ")
                    break
                    
                buy_quantity = int(raw_quantity)
                
                if buy_quantity > product_list[i]["quantity"]:
                    print("Số lượng trong kho không đủ để bán")
                    break
                
                product_list[i]["quantity"] -= buy_quantity
                product_list[i]["sold"] += buy_quantity
                
                discounted_price = product_list[i]["price"] * (100 - product_list[i]["discount"]) / 100
                total_payment = int(discounted_price * buy_quantity)
                
                print("-> Giao dịch bán hàng thành công!")
                print(f"   Tổng tiền khách cần thanh toán: {total_payment:,} VNĐ")
                break
                
        if not is_found:
            print("Không tìm thấy sản phẩm cần bán")

    elif user_choice == "3":
        print("\n--- XỬ LÝ ĐỔI TRẢ SẢN PHẨM ---")
        raw_id = input("Nhập mã sản phẩm khách muốn đổi/trả: ")
        clean_id = raw_id.strip().upper()
        
        is_found = False
        for i in range(len(product_list)):
            if product_list[i]["product_id"] == clean_id:
                is_found = True
                raw_quantity = input("Nhập số lượng đổi/trả: ").strip()
                
                if not raw_quantity.isdigit() or int(raw_quantity) <= 0:
                    print("Số lượng đổi/trả không hợp lệ")
                    break
                    
                return_quantity = int(raw_quantity)
                
                if return_quantity > product_list[i]["sold"]:
                    print("Số lượng đổi/trả không được vượt quá số lượng đã bán")
                    break
                
                product_list[i]["sold"] -= return_quantity
                product_list[i]["quantity"] += return_quantity
                product_list[i]["returned"] += return_quantity
                
                discounted_price = product_list[i]["price"] * (100 - product_list[i]["discount"]) / 100
                total_refund = int(discounted_price * return_quantity)
                
                print("-> Nghiệp vụ đổi trả hàng hoàn tất!")
                print(f"   Số tiền hoàn lại cho khách (sau chiết khấu): {total_refund:,} VNĐ")
                break
                
        if not is_found:
            print("Không tìm thấy sản phẩm cần đổi trả")

    elif user_choice == "4":
        print("\n--- ÁP DỤNG GIẢM GIÁ ---")
        raw_id = input("Nhập mã sản phẩm cần áp dụng giảm giá: ")
        clean_id = raw_id.strip().upper()
        
        is_found = False
        for i in range(len(product_list)):
            if product_list[i]["product_id"] == clean_id:
                is_found = True
                raw_discount = input("Nhập phần trăm giảm giá (0 - 70): ").strip()
                
                if not raw_discount.isdigit():
                    print("Phần trăm giảm giá không hợp lệ")
                    break
                    
                discount_value = int(raw_discount)
                
                if discount_value < 0 or discount_value > 70:
                    print("Phần trăm giảm giá không hợp lệ")
                    break
                
                product_list[i]["discount"] = discount_value
                print(f"-> Cập nhật chiết khấu thành công! Sản phẩm [{product_list[i]['product_name']}] hiện giảm: {discount_value}%")
                break
                
        if not is_found:
            print("Không tìm thấy sản phẩm cần áp dụng giảm giá")

    elif user_choice == "5":
        print("\n--- NHẬP THÊM HÀNG VÀO KHO CỬA HÀNG ---")
        raw_id = input("Nhập mã sản phẩm cần nhập thêm: ")
        clean_id = raw_id.strip().upper()
        
        is_found = False
        for i in range(len(product_list)):
            if product_list[i]["product_id"] == clean_id:
                is_found = True
                raw_quantity = input("Nhập số lượng nhập thêm: ").strip()
                
                if not raw_quantity.isdigit() or int(raw_quantity) <= 0:
                    print("Số lượng nhập kho không hợp lệ")
                    break
                    
                import_quantity = int(raw_quantity)
                
                product_list[i]["quantity"] += import_quantity
                print(f"-> Nhập hàng thành công! Số lượng tồn kho mới của [{product_list[i]['product_name']}] là: {product_list[i]['quantity']}")
                break
                
        if not is_found:
            print("Không tìm thấy sản phẩm")

    elif user_choice == "6":
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")