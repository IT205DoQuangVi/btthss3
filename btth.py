while True:
    print("\n--- CHƯƠNG TRÌNH QUẢN LÝ CHẤM CÔNG ---")
    while True:
        try:
            num_employees = int(input("Nhập số lượng nhân viên cần quản lý: "))
            if num_employees > 0:
                break
            print("Số lượng nhân viên phải lớn hơn 0. Vui lòng nhập lại!")
        except ValueError:
            print("Dữ liệu không hợp lệ. Vui lòng nhập một số nguyên!")
    for i in range(1, num_employees + 1):
        print(f"\nNhập thông tin cho nhân viên thứ {i}:")
        
        # Nhập tên nhân viên
        name = input("Tên nhân viên: ").strip()
        while not name:
            print("Tên nhân viên không được để trống!")
            name = input("Tên nhân viên: ").strip()
        while True:
            try:
                days_worked = int(input("Số ngày đi làm: "))
                if 0 <= days_worked <= 31:
                    break
                print("Số ngày đi làm trong tháng phải nằm trong khoảng từ 0 đến 31!")
            except ValueError:
                print("Dữ liệu không hợp lệ. Vui lòng nhập số nguyên!")
        print("-" * 35)
        print(f"Nhân viên: {name}")
        print(f"Số ngày đi làm: {days_worked} ngày")
        
        if days_worked < 20:
            print("Đánh giá: Cần cải thiện chuyên cần")
        else:
            print("Đánh giá: Nhân viên chuyên cần tốt")
        print("-" * 35)
    while True:
        choice = input("\nBạn có muốn tiếp tục chương trình không? (y/n): ").strip().lower()
        if choice in ['y', 'n']:
            break
        print("Lựa chọn không hợp lệ! Vui lòng chỉ nhập 'y' để tiếp tục hoặc 'n' để dừng.")

    if choice == 'n':
        print("\nChương trình kết thúc. Tạm biệt!")
        break