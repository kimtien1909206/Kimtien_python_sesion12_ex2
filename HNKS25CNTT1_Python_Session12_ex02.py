saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]

while True:
    print("""
===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====
1. Xem danh sách sổ tiết kiệm
2. Mở sổ tiết kiệm mới
3. Cập nhật thông tin sổ tiết kiệm
4. Tất toán sổ tiết kiệm
5. Tính lãi dự kiến
6. Kiểm tra rút trước hạn
7. Thoát chương trình
========================================================
""")
    choice = input("Nhập lựa chọn: ")
    if choice == "1":
        if len(saving_accounts) == 0:
            print("Danh sách sổ tiết kiệm hiện đang trống")
        else:
            print("\nDanh sách sổ tiết kiệm:\n")
            index = 1
            for account in saving_accounts:
                print(f"{index}. Mã sổ: {account['account_id']} | "
                      f"Khách hàng: {account['customer_name']} | "
                      f"Số tiền gửi: {account['balance']} | "
                      f"Kỳ hạn: {account['term_months']} tháng | "
                      f"Lãi suất: {account['interest_rate']}%/năm | "
                      f"Trạng thái: {account['status']}")
                index += 1
    elif choice == "2":
        account_id = input("Nhập mã sổ tiết kiệm: ").strip().upper()
        exists = False
        for account in saving_accounts:
            if account["account_id"] == account_id:
                exists = True
                break
        if exists:
            print("Mã sổ tiết kiệm đã tồn tại!")
            continue
        customer_name = input("Nhập tên khách hàng: ").strip()
        if customer_name == "":
            print("Tên khách hàng không được để trống")
            continue
        balance = input("Nhập số tiền gửi: ")
        if not balance.isdigit():
            print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
            continue
        balance = int(balance)
        if balance <= 0:
            print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
            continue
        term_months = input("Nhập kỳ hạn gửi theo tháng: ")
        if not term_months.isdigit():
            print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
            continue
        term_months = int(term_months)
        if term_months <= 0:
            print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
            continue
        try:
            interest_rate = float(input("Nhập lãi suất năm: "))
            if interest_rate <= 0:
                print("Lãi suất không hợp lệ!")
                continue
        except:
            print("Lãi suất không hợp lệ!")
            continue
        new_account = {
            "account_id": account_id,
            "customer_name": customer_name,
            "balance": balance,
            "term_months": term_months,
            "interest_rate": interest_rate,
            "status": "active"
        }
        saving_accounts.append(new_account)
        print("Mở sổ tiết kiệm thành công")
    elif choice == "3":
        account_id = input("Nhập mã sổ cần cập nhật: ").strip().upper()
        found = False
        for account in saving_accounts:
            if account["account_id"] == account_id:
                found = True
                if account["status"] == "closed":
                    print("Không thể cập nhật sổ tiết kiệm đã tất toán!")
                    break
                customer_name = input("Nhập tên khách hàng mới: ").strip()
                if customer_name == "":
                    print("Tên khách hàng không được để trống")
                    break
                balance = input("Nhập số tiền gửi mới: ")
                if not balance.isdigit():
                    print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                    break
                balance = int(balance)
                if balance <= 0:
                    print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                    break
                term_months = input("Nhập kỳ hạn mới: ")
                if not term_months.isdigit():
                    print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                    break
                term_months = int(term_months)
                if term_months <= 0:
                    print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                    break
                try:
                    interest_rate = float(input("Nhập lãi suất mới: "))
                    if interest_rate <= 0:
                        print("Lãi suất không hợp lệ!")
                        break
                except:
                    print("Lãi suất không hợp lệ!")
                    break
                account["customer_name"] = customer_name
                account["balance"] = balance
                account["term_months"] = term_months
                account["interest_rate"] = interest_rate
                print("Cập nhật thành công")
                break
        if found == False:
            print("Không tìm thấy mã sổ tiết kiệm!")
    elif choice == "4":
        account_id = input("Nhập mã sổ cần tất toán: ").strip().upper()
        found = False
        for account in saving_accounts:
            if account["account_id"] == account_id:
                found = True
                account["status"] = "closed"
                print("Tất toán sổ tiết kiệm thành công")
                break
        if found == False:
            print("Không tìm thấy mã sổ tiết kiệm")
    elif choice == "5":
        account_id = input("Nhập mã sổ cần tính lãi: ").strip().upper()
        found = False
        for account in saving_accounts:
            if account["account_id"] == account_id:
                found = True
                if account["status"] == "closed":
                    print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                    break
                interest = account["balance"] * account["interest_rate"] / 100 * account["term_months"] / 12
                total = account["balance"] + interest
                print("Tiền lãi dự kiến:", interest)
                print("Tổng tiền nhận:", total)
                break
        if found == False:
            print("Không tìm thấy mã sổ tiết kiệm")
    elif choice == "6":
        account_id = input("Nhập mã sổ cần kiểm tra: ").strip().upper()
        found = False
        for account in saving_accounts:
            if account["account_id"] == account_id:
                found = True
                if account["status"] == "closed":
                    print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                    break
                real_months = input("Nhập số tháng thực gửi: ")
                if not real_months.isdigit():
                    print("Số tháng thực gửi không hợp lệ!")
                    break
                real_months = int(real_months)
                if real_months <= 0:
                    print("Số tháng thực gửi không hợp lệ!")
                    break
                if real_months < account["term_months"]:
                    rate = 0.5
                    print("Khách hàng rút trước hạn")
                else:
                    rate = account["interest_rate"]
                    print("Khách hàng đủ điều kiện hưởng lãi đúng hạn")
                interest = account["balance"] * rate / 100 * real_months / 12
                total = account["balance"] + interest
                print("Tiền lãi thực nhận:", interest)
                print("Tổng tiền thực nhận:", total)
                break
        if found == False:
            print("Không tìm thấy mã sổ tiết kiệm")
    elif choice == "7":
        print("Thoát chương trình")
        break