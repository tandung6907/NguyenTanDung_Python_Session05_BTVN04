# Input:  số chi nhánh, mỗi chi nhánh có 2 lớp, số học viên đi học mỗi lớp
# Output: trạng thái từng lớp ngay sau khi nhập
#
# Quy tắc đánh giá:
#   >= 20 học viên  -> Lớp học ổn định
#   1-19 học viên   -> Lớp cần được nhắc nhở theo dõi
#   = 0 học viên    -> Lớp vắng toàn bộ, bỏ qua đánh giá
#   < 0 học viên    -> Không hợp lệ, yêu cầu nhập lại
#
# Thuật toán:
#   1. Nhập số chi nhánh
#   2. Vòng ngoài: duyệt từng chi nhánh
#   3. Vòng trong: duyệt 2 lớp của chi nhánh đó
#      a. Dùng while để nhập lại nếu số học viên âm (bẫy 1)
#      b. Nếu = 0: in thông báo vắng, bỏ qua đánh giá (bẫy 2 - continue)
#      c. Đánh giá trạng thái và in kết quả

CLASS_COUNT = 2  # Mỗi chi nhánh cố định 2 lớp

branch_count = int(input("Nhập số lượng chi nhánh: "))

for branch in range(1, branch_count + 1):
    print(f"Chi nhánh {branch}:")

    for class_num in range(1, CLASS_COUNT + 1):

        # Bẫy 1: nhập lại nếu số học viên âm
        while True:
            student_count = int(input(f"  Nhập số học viên đi học của lớp {class_num}: "))
            if student_count >= 0:
                break
            print("  Số học viên không hợp lệ. Vui lòng nhập lại.")

        # Bẫy 2: lớp vắng toàn bộ -> bỏ qua đánh giá trạng thái
        if student_count == 0:
            print(f"  Chi nhánh {branch} - Lớp {class_num}: Lớp vắng toàn bộ!")
            continue

        # Đánh giá trạng thái lớp học
        if student_count >= 20:
            status = "Lớp học ổn định"
        else:
            status = "Lớp cần được nhắc nhở theo dõi"

        print(f"  Chi nhánh {branch} - Lớp {class_num}: {status}")