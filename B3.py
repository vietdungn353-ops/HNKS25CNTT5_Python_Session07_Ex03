#Input: 
# Biến lưu chức năng người dùng chọn -> int
# Biến cho người dùng nhập để tìm kiếm nhân viên 
# theo mã ID -> str
#
# Output:
# Chức năng 1: Hiển thị được chuỗi dữ liệu gốc -> str
# Chức năng 2: Tiến hành đưa ra báo cáo khi đã chuẩn 
# hóa dữ liệu
# Chức năng 3: Đưa ra nhân viên khi người dùng nhập
# đúng ID
# Nếu không tìm thấy: Hiển thị thông báo "Không tìm
# thấy nhân viên"
# Chức năng 4: Trước khi thoát chương trình cần đưa 
# ra thông báo "Thoát chương trình"
#
# Luồng:
# Đầu tiên, tiến hành lấy dữ liệu từ người dùng để chọn
# chức năng mong muốn(input), sau đó khi người dùng nhập 
# sai với phần nhập lựa chọn cần cho người dùng nhập lại
# đến khi nhập đúng (while), muốn kết thúc cần nhập chức
# năng 4. Người dùng nhập chức năng nào thì thực hiện chức
# năng đó, sau khi thực hiện tiếp tục hiển thị màn hình 
# MENU để người dùng nhập lựa chọn.

raw_data = " eMP-001; nguyen van a ;0987654321; sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C; 0988abc123 ; IT "

while True:
    choice = input("""
                ==== HỆ THONG QUẢN LÝ NHAN SỰ =====
                1. Hien thị chuoi du lieu goc
                2. Chuẩn hóa du lieu và in bao cáo
                3. Tim kiem nhan vien theo ma ID
                4. Thoat chuong trình

                Hãy nhập lựa chọn của bạn: 
            """)
    if choice.isdigit():
        choice = int(choice)
        match choice:
            case 1:
                print(raw_data)
            case 2:
                info_user = raw_data.split("|")
                for i in range(len(info_user)):
                    user_id = info_user[i].split(";")[0].strip().upper()
                    user_full_name = info_user[i].split(";")[1].strip().title()
                    department = info_user[i].split(";")[3].strip().upper()
                    phone = info_user[i].split(";")[2].strip().replace("-", "")
                    if phone.isdigit():
                        hidden_phone = "******" + phone[-4:]
                    else:
                        hidden_phone = "Invalid Format"
                    print(f"""
                    Nhân viên thứ: {i+1}
                    ID: {user_id}
                    Họ và tên: {user_full_name}
                    Phòng ban: {department}
                    Số điện thoại: {hidden_phone}
                    """)
            case 3:
                search_id = input("Nhập mã ID cần tìm: ").strip().upper()

                info_user = raw_data.split("|")

                found = False

                for i in range(len(info_user)):
                    parts = info_user[i].split(";")

                    user_id = parts[0].strip().upper()
                    user_full_name = parts[1].strip().title()
                    phone = parts[2].strip().replace("-", "")
                    department = parts[3].strip().upper()

                    if phone.isdigit():
                        hidden_phone = "******" + phone[-4:]
                    else:
                        hidden_phone = "Invalid Format"

                    if user_id == search_id:
                        found = True

                        print(f"""
                        ===== THÔNG TIN NHÂN VIÊN =====
                        ID: {user_id}
                        Họ tên: {user_full_name}
                        Phòng ban: {department}
                        Số điện thoại: {hidden_phone}
                        """)

                if not found:
                    print("Không tìm thấy nhân viên")
            case 4:
                print("Kết thúc chương trình")
                break
            case _:
                print("Lựa chọn không hợp lệ")
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")