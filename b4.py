student_records = [
    {
        "student_id": "SV001",
        "name": "Nguyễn Văn A",
        "math": 8.5,
        "physics": 7.0,
        "chemistry": 9.0
    },
    {
        "student_id": "SV002",
        "name": "Trần Thị B",
        "math": 4.0,
        "physics": 5.5,
        "chemistry": 5.0
    },
    {
        "student_id": "SV003",
        "name": "Lê Văn C",
        "math": 9.5,
        "physics": 9.0,
        "chemistry": 8.5
    }
]
while True:
    print("===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI UNIVERSITY =====")
    print("1. Xem bảng điểm và học lực")
    print("2. Cập nhật điểm thi sinh viên")
    print("3. Báo cáo thống kê (Đỗ/Trượt)")
    print("4. Tìm sinh viên Thủ khoa")
    print("5. Thoát chương trình")
    print("=======================================================")
    try:
        choice = int(input("Chọn chức năng (1-5): "))
    except ValueError:
        print("Lựa chọn không hợp lệ")
        continue
    if choice == 1:
        def display_grades(records):
            for item in student_records:
                average = (item["math"] + item["physics"] + item["chemistry"]) / 3
                if average >= 8.0:
                    print("Giỏi")
                elif average >= 6.5 and average < 8:
                    print("Khá")
                elif average >= 5 and average < 6.5:
                    print("Trung bình")
                elif average < 5:
                    print("Yếu")
        def show_score():
             print("STT | Mã SV | Tên SV | Toán | Lý | Hóa | Điểm TB | Học lực")
             for i, item in enumerate(student_records, start = 1):
                print(i, item)
             display_grades(student_records)
        show_score()
    elif choice == 2:
        def update_score():
            find_id = input("Nhập mã sinh viên cần cập nhật điểm: ")
            found = False
            for std in student_records:
                if std["student_id"] == find_id:
                    found = True
                    break
                else:
                    print("Không tìm thấy mã sinh viên trong danh sách")
            if found:
                new_math = float(input("Nhập điểm toán mới: "))
                new_physics = float(input("Nhập điểm lý mới: "))
                new_chemistry = float(input("Nhập điểm hóa mới: "))
                std["math"] = new_math
                std["physics"] = new_physics
                std["chemistry"] = new_chemistry
                print("Cập nhật thành công")
                print("Danh sách sau khi cập nhật là: ", student_records)
        update_score()
    elif choice == 3:
        def report_statistics():
            passed = 0
            failed = 0
            for item in student_records:
                average = (item["math"] + item["physics"] + item["chemistry"]) / 3
                if average >= 5.0:
                    passed += 1
                else:
                    failed += 1
            print(f"Số sinh viên đỗ: {passed}")
            print(f"Số sinh viên trượt: {failed}")
        report_statistics()
    elif choice == 4:
        def find_top_student():
            top_student = None
            highest_average = 0
            for item in student_records:
                average = (item["math"] + item["physics"] + item["chemistry"]) / 3
                if average > highest_average:
                    highest_average = average
                    top_student = item
            print("Sinh viên Thủ khoa là:")
            print(top_student)
        find_top_student()
    elif choice == 5:
        print("Thoát chương trình...")
        break