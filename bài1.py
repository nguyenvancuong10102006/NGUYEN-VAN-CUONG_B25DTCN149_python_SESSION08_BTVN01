hashtags_list = []
description = ""

#Input: dữ liệu nhập từ bàn phím chuỗi cho tên tài khoản, tiêu đề, mô tả, hashtag; số nguyên cho lựa chọn menu
#Output: báo cáo thống kê, kết quả chuẩn hóa, thông báo hợp lệ/không hợp lệ, mô tả sau khi thay thế từ khóa

# GIẢI PHÁP:
#in menu ngay đầu chương trình
#Dùng vòng lặp while True để cho phép người dùng chọn chức năng nhiều lần
# Kiểm tra dữ liệu bằng if, else
# Sử dụng list để lưu danh sách hashtag
# Các phương thức chuỗi: title(), lower(), upper(), split(), replace(), count()

# Pseudocode
# tạo ra menu
# khởi tạo hashtags_list = []
# khởi tạo description = ""
# while True:
#nhập lựa chọn
#nếu lựa chọn == 1:
#nhập username, title, description, hashtags
#kiểm tra rỗng
#xử lý thống kê và in kết quả
#elif lựa chọn == 2:
#nhập username
#chuẩn hóa thành @username.lower()
#elif lựa chọn == 3:
#nhập hashtag
#kiểm tra hợp lệ theo quy tắc
#nếu hợp lệ → thêm vào hashtags_list
#elif lựa chọn == 4:
#nhập keyword và replacement
#kiểm tra keyword trong description
#nếu có → thay thế và in kết quả
#nếu không → báo không tìm thấy
#elif lựa chọn == 5:
#in "Thoát chương trình"
#break
#else:
#báo lỗi lựa chọn không hợp lệ

print("+---------------------------------------------+")
print("|      HỆ THỐNG QUẢN LÝ NỘI DUNG TIKTOK       |")
print("+---------------------------------------------+")
print("| 1. Nhập và phân tích thông tin video        |")
print("| 2. Chuẩn hóa tên tài khoản                  |")
print("| 3. Kiểm tra tính hợp lệ của hashtag         |")
print("| 4. Tìm kiếm và thay thế từ khóa trong mô tả |")
print("| 5. Thoát chương trình                       |")
print("+---------------------------------------------+")

while True:
    choice = int(input("Mời bạn chọn chức năng (1-5): "))

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5")
        continue

    if choice == 1:
        username = input("Nhập tên tài khoản: ").strip()
        if not username:
            print("Tên tài khoản không được rỗng")
            continue

        title = input("Nhập tiêu đề video: ").strip().title()
        description = input("Nhập mô tả video: ").strip()
        if not description:
            print("Mô tả video không được rỗng")
            continue

        hashtags = input("Nhập danh sách hashtag (cách nhau bởi dấu phẩy): ")
        hashtags_list = [h.strip() for h in hashtags.split(",") if h.strip()]

        print("\n--- Báo cáo thống kê ---")
        print("Tên tài khoản:", username)
        print("Tiêu đề:", title)
        print("Mô tả:", description)
        print("Độ dài mô tả:", len(description))
        print("Số lượng từ trong mô tả:", len(description.split()))
        print("Danh sách hashtag:", hashtags_list)
        print("Số lượng hashtag:", len(hashtags_list))
        print("Mô tả chữ thường:", description.lower())
        print("Mô tả chữ hoa:", description.upper())

    elif choice == 2:
        username = input("Nhập tên tài khoản: ").strip()
        if not username:
            print("Tên tài khoản không được rỗng")
            continue
        print("Tên ban đầu:", username)
        print("Tên chuẩn hóa:", "@" + username.lower())

    elif choice == 3:
        hashtag = input("Nhập hashtag: ").strip()
        if not hashtag:
            print("Hashtag không được rỗng")
        elif not hashtag.startswith("#"):
            print("Hashtag phải bắt đầu bằng ký tự #")
        elif " " in hashtag:
            print("Hashtag không được chứa khoảng trắng")
        elif len(hashtag) < 2:
            print("Hashtag phải có ít nhất 2 ký tự")
        elif not all(c.isalnum() or c == "_" for c in hashtag[1:]):
            print("Hashtag chỉ nên dùng chữ cái, số hoặc _")
        else:
            print("Hashtag hợp lệ")
            hashtags_list.append(hashtag)

    elif choice == 4:
        if not description:
            print("Bạn chưa nhập mô tả video ở chức năng 1")
            continue
        keyword = input("Nhập từ khóa cần tìm: ")
        replacement = input("Nhập từ khóa thay thế: ")
        count = description.count(keyword)
        if count > 0:
            description = description.replace(keyword, replacement)
            print("Mô tả sau khi thay thế:", description)
            print("Số lần xuất hiện:", count)
        else:
            print("Không tìm thấy từ khóa trong mô tả")

    elif choice == 5:
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại")