students = [
    {
        "student_id": "RA001",
        "name": "Nguyễn Văn A",
        "math_score": 8.5,
        "english_score": 7.0
    },
    {
        "student_id": "RA002",
        "name": "Trần Thị B",
        "math_score": 9.0,
        "english_score": 9.5
    }
]

def input_student_id():
    return input("Nhập mã sinh viên: ")


def input_student_name():
    return input("Nhập tên sinh viên: ")


def input_math_score():
    return float(input("Nhập điểm Toán: "))


def input_english_score():
    return float(input("Nhập điểm Tiếng Anh: "))


students = [
    {
        "student_id": "RA001",
        "name": "Nguyễn Văn A",
        "math_score": 8.5,
        "english_score": 7.0
    },
    {
        "student_id": "RA002",
        "name": "Trần Thị B",
        "math_score": 9.0,
        "english_score": 9.5
    }
]


# Hiển thị 1 sinh viên
def info_student(stu):
    print(
        f"Mã: {stu['student_id']:<10} | "
        f"Tên: {stu['name']:<20} | "
        f"Toán: {stu['math_score']:<5} | "
        f"Tiếng Anh: {stu['english_score']:<5}"
    )


# Hiển thị toàn bộ danh sách
def show_students():
    if len(students) == 0:
        print("Danh sách trống!")
        return

    print("\n===== DANH SÁCH SINH VIÊN =====")
    for student in students:
        info_student(student)


# Thêm sinh viên mới
def create_student():
    return {
        "student_id": input_student_id(),
        "name": input_student_name(),
        "math_score": input_math_score(),
        "english_score": input_english_score()
    }


def new_student():
    student = create_student()
    students.append(student)
    print("Thêm sinh viên thành công!")


# Cập nhật điểm theo mã sinh viên
def update_score():
    student_id = input("Nhập mã sinh viên cần cập nhật: ")

    for student in students:
        if student["student_id"] == student_id:
            student["math_score"] = float(input("Điểm Toán mới: "))
            student["english_score"] = float(input("Điểm Tiếng Anh mới: "))
            print("Cập nhật thành công!")
            return

    print("Không tìm thấy sinh viên!")


# Đánh giá học lực
def rank_student(avg):
    if avg >= 8:
        return "Giỏi"
    elif avg >= 6.5:
        return "Khá"
    elif avg >= 5:
        return "Trung Bình"
    else:
        return "Yếu"


# Đánh giá toàn bộ sinh viên
def evaluate_students():
    print("\n===== ĐÁNH GIÁ HỌC LỰC =====")

    for student in students:
        avg = (student["math_score"] + student["english_score"]) / 2

        print(
            f"{student['student_id']} - "
            f"{student['name']} | "
            f"Điểm TB: {avg:.2f} | "
            f"Xếp loại: {rank_student(avg)}"
        )


# MENU
while True:
    print("\n===== QUẢN LÝ SINH VIÊN =====")
    print("1. Hiển thị danh sách sinh viên")
    print("2. Thêm sinh viên mới")
    print("3. Cập nhật điểm thi theo mã sinh viên")
    print("4. Đánh giá học lực toàn bộ sinh viên")
    print("5. Thoát")

    choice = input("Nhập lựa chọn: ")

    if choice == "1":
        show_students()

    elif choice == "2":
        new_student()

    elif choice == "3":
        update_score()

    elif choice == "4":
        evaluate_students()

    elif choice == "5":
        print("Thoát chương trình!")
        break

    else:
        print("Lựa chọn không hợp lệ!")

        # ===== PHÂN TÍCH THIẾT KẾ HÀM THÊM SINH VIÊN =====

# 1. Có thể tách phần nhập mã sinh viên, tên sinh viên,
# điểm Toán và điểm Tiếng Anh thành các hàm riêng được không?
#
# Trả lời: Có.
#
# Việc tách thành các hàm riêng giúp mỗi hàm chỉ thực hiện
# một nhiệm vụ duy nhất, làm cho chương trình dễ đọc,
# dễ bảo trì và dễ kiểm tra lỗi hơn.


# 2. Tại sao không nên viết toàn bộ việc nhập dữ liệu
# trong một hàm new_student() quá dài?
#
# Vì khi một hàm đảm nhận quá nhiều nhiệm vụ:
# - Khó đọc code.
# - Khó kiểm tra lỗi.
# - Khó tái sử dụng ở những chức năng khác.
#
# Ví dụ:
# Nếu sau này cần nhập lại tên sinh viên hoặc nhập điểm
# ở chức năng khác thì phải viết lại code.


# 3. Cách thiết kế tốt hơn là gì?
#
# Tách mỗi thao tác nhập dữ liệu thành một hàm riêng:
#
# input_student_id()      -> nhập mã sinh viên
# input_student_name()    -> nhập tên sinh viên
# input_math_score()      -> nhập điểm Toán
# input_english_score()   -> nhập điểm Tiếng Anh
#
# Sau đó hàm new_student() chỉ có nhiệm vụ gọi các hàm trên
# để tạo một sinh viên mới và thêm vào danh sách.


# 4. Các hàm nhập dữ liệu nên dùng lệnh gì để trả về giá trị?
#
# Nên sử dụng lệnh:
# return
#
# Ví dụ:
#
# def input_student_name():
#     return input("Nhập tên sinh viên: ")
#
# Lệnh return giúp trả dữ liệu về nơi gọi hàm để tiếp tục xử lý.


# 5. Ưu điểm của cách thiết kế này
#
# - Tuân thủ nguyên tắc một hàm một nhiệm vụ.
# - Dễ tái sử dụng code.
# - Dễ bảo trì và mở rộng hệ thống.
# - Giảm khả năng phát sinh lỗi.
# - Chương trình rõ ràng và chuyên nghiệp hơn.