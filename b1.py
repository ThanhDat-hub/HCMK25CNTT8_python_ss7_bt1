# (1) Phân tích lỗi
# Trong Python, chuỗi (string) là kiểu dữ liệu bất biến (immutable).
# Điều này có nghĩa là:
# Các phương thức như .strip(), .title(), .upper(), .lower()
# không thay đổi trực tiếp chuỗi gốc
# mà sẽ tạo ra một chuỗi mới và trả về kết quả đó

# Vì sao student_name.strip() không làm thay đổi trực tiếp biến student_name?
# Vì:
# student_name.strip()
# chỉ gọi hàm xử lý chuỗi nhưng không lưu kết quả lại.

# Vì sao student_name.title() không tạo ra "Nguyen Van A"?
# Vì:
# student_name.title()
# cũng chỉ tạo chuỗi mới rồi bỏ đi ngay sau đó.
# Biến student_name vẫn chứa:
# "  nguYEn vAn a  "

# Vì sao student_code.upper() không làm mã học viên chuyển thành chữ hoa?
# Vì kết quả của .upper() không được gán lại:
# student_code.upper()
# đã tạo ra:
# "  RK-001-PYTHON  "
# nhưng biến student_code không đổi.

# Vì sao email.lower() không làm email chuyển thành chữ thường?
# Tương tự:
# email.lower()
# trả về chuỗi mới nhưng không lưu lại nên email vẫn giữ giá trị cũ.
# Muốn các phương thức xử lý chuỗi có hiệu lực cần làm gì?
# Cần gán lại kết quả cho biến:
# student_name = student_name.strip()
# hoặc có thể viết gộp:
# student_name = student_name.strip().title()

# (2) Source code đúng chuẩn
student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "

student_name = student_name.strip().title()
student_code = student_code.strip().upper()
email = email.strip().lower()

print("Họ tên:", student_name)
print("Mã học viên:", student_code)
print("Email:", email)