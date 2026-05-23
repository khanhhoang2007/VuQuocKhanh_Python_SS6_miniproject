# =========================
# HỆ THỐNG QUẢN LÝ TỒN KHO
# =========================

# Khởi tạo tồn kho
laptop = 0
phone = 0
tablet = 0

while True:
    print("\n===== MENU QUẢN LÝ KHO =====")
    print("1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo tồn kho thấp")
    print("5. Thoát chương trình")

    choice = input("Chọn chức năng: ")

    # =========================
    # 1. XEM BÁO CÁO TỒN KHO
    # =========================
    if choice == "1":
        print("\n===== BÁO CÁO TỒN KHO =====")

        print(f"Laptop: {laptop}")
        print(f"Phone: {phone}")
        print(f"Tablet: {tablet}")

        print("\n===== BIỂU ĐỒ TỒN KHO =====")

        print(f"Laptop ({laptop}): ", end="")
        for i in range(laptop):
            print("*", end="")
        print()

        print(f"Phone ({phone}): ", end="")
        for i in range(phone):
            print("*", end="")
        print()

        print(f"Tablet ({tablet}): ", end="")
        for i in range(tablet):
            print("*", end="")
        print()

    # =========================
    # 2. NHẬP KHO
    # =========================
    elif choice == "2":
        print("\n===== NHẬP KHO =====")
        print("1. Laptop")
        print("2. Phone")
        print("3. Tablet")

        product = input("Chọn mặt hàng: ")

        # Validation số lượng
        while True:
            quantity = int(input("Nhập số lượng cần thêm: "))

            if quantity < 0:
                print("Số lượng không hợp lệ, vui lòng nhập lại!")
            else:
                break

        if product == "1":
            laptop += quantity
            print("Nhập kho Laptop thành công!")

        elif product == "2":
            phone += quantity
            print("Nhập kho Phone thành công!")

        elif product == "3":
            tablet += quantity
            print("Nhập kho Tablet thành công!")

        else:
            print("Mặt hàng không hợp lệ!")

    # =========================
    # 3. XUẤT KHO
    # =========================
    elif choice == "3":
        print("\n===== XUẤT KHO =====")
        print("1. Laptop")
        print("2. Phone")
        print("3. Tablet")

        product = input("Chọn mặt hàng: ")

        # Validation số lượng
        while True:
            quantity = int(input("Nhập số lượng cần xuất: "))

            if quantity < 0:
                print("Số lượng không hợp lệ, vui lòng nhập lại!")
            else:
                break

        if product == "1":
            if quantity > laptop:
                print("Không đủ hàng!")
            else:
                laptop -= quantity
                print("Xuất kho Laptop thành công!")

        elif product == "2":
            if quantity > phone:
                print("Không đủ hàng!")
            else:
                phone -= quantity
                print("Xuất kho Phone thành công!")

        elif product == "3":
            if quantity > tablet:
                print("Không đủ hàng!")
            else:
                tablet -= quantity
                print("Xuất kho Tablet thành công!")

        else:
            print("Mặt hàng không hợp lệ!")

    # =========================
    # 4. CẢNH BÁO TỒN KHO THẤP
    # =========================
    elif choice == "4":
        print("\n===== CẢNH BÁO TỒN KHO =====")

        if laptop < 10:
            print(f"[CẢNH BÁO] Laptop sắp hết (Chỉ còn {laptop} sản phẩm)")

        if phone < 10:
            print(f"[CẢNH BÁO] Phone sắp hết (Chỉ còn {phone} sản phẩm)")

        if tablet < 10:
            print(f"[CẢNH BÁO] Tablet sắp hết (Chỉ còn {tablet} sản phẩm)")

    # =========================
    # 5. THOÁT CHƯƠNG TRÌNH
    # =========================
    elif choice == "5":
        print("Đã thoát chương trình.")
        break

    # =========================
    # NHẬP SAI MENU
    # =========================
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")