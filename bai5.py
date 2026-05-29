
branch_count = int(input("Nhập số lượng chi nhánh: "))

for branch_index in range(1, branch_count + 1):

    print(f"\nChi nhánh {branch_index}:")

    for class_index in range(1, 3):

        student_count = int(
            input(
                f"Nhập số học viên đi học của lớp {class_index}: "
            )
        )

        while student_count < 0:
            print("Số học viên không hợp lệ. Vui lòng nhập lại.")

            student_count = int(
                input(
                    f"Nhập lại số học viên của lớp {class_index}: "
                )
            )

        if student_count == 0:
            print(
                f"Chi nhánh {branch_index} - Lớp {class_index}: "
                "Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái."
            )

        elif student_count >= 20:
            print(
                f"Chi nhánh {branch_index} - Lớp {class_index}: "
                "Lớp học ổn định"
            )

        else:
            print(
                f"Chi nhánh {branch_index} - Lớp {class_index}: "
                "Lớp cần được nhắc nhở theo dõi"
            )