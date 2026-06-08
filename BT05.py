student_records = [
    {
        "student_id": "RA01",
        "name": "Nguyễn Văn Code",
        "current_points": 1500,
        "spent_points": 500,
        "refunded_points": 0,
        "multiplier": 1.0
    },
    {
        "student_id": "RA02",
        "name": "Trần Thị Bug",
        "current_points": 800,
        "spent_points": 1200,
        "refunded_points": 100,
        "multiplier": 1.5
    },
    {
        "student_id": "RA03",
        "name": "Lê Văn Fix",
        "current_points": 300,
        "spent_points": 0,
        "refunded_points": 0,
        "multiplier": 2.0
    }
]


def find_student(records, student_id):
    for i in range(len(records)):
        if records[i]["student_id"] == student_id:
            return i
    return -1


def get_status(current_points):
    if current_points < 500:
        return "Cần tích lũy thêm"
    elif current_points <= 1500:
        return "Thành viên tiềm năng"
    else:
        return "Thành viên ưu tú"


def validate_positive_int(value_str):
    if value_str == "":
        return False
    if value_str.isdigit() == False:
        return False
    if int(value_str) <= 0:
        return False
    return True


def validate_multiplier(value_str):
    if value_str == "":
        return False
    parts = value_str.split(".")
    if len(parts) == 1 and parts[0].isdigit():
        m = float(value_str)
        if m < 1.0 or m > 3.0:
            return False
        return True
    if len(parts) == 2 and parts[0].isdigit() and parts[1].isdigit():
        m = float(value_str)
        if m < 1.0 or m > 3.0:
            return False
        return True
    return False


def display_statements(records):
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu học viên.")
        return

    print("\n--- SAO KÊ ĐIỂM SỐ ---")
    for i in range(len(records)):
        s = records[i]
        status = get_status(s["current_points"])
        print(f"{i + 1}. Mã: {s['student_id']} | Tên: {s['name']} | Hiện có: {s['current_points']} | Đã tiêu: {s['spent_points']} | Hoàn trả: {s['refunded_points']} | Hệ số: x{s['multiplier']} | Trạng thái: {status}")
    print("----------------------")


def redeem_rewards(records):
    student_id = input("Nhập mã học viên đổi quà: ").strip().upper()
    index = find_student(records, student_id)

    if index == -1:
        print("Không tìm thấy hồ sơ học viên!")
        return

    while True:
        points_str = input("Nhập số điểm cần tiêu: ")
        if validate_positive_int(points_str) == False:
            print("Vui lòng nhập số nguyên dương!")
        else:
            points = int(points_str)
            if points > records[index]["current_points"]:
                print("Số dư điểm không đủ để thực hiện giao dịch!")
            else:
                records[index]["current_points"] = records[index]["current_points"] - points
                records[index]["spent_points"] = records[index]["spent_points"] + points
                print(f">> Giao dịch thành công! '{records[index]['name']}' đã tiêu {points} điểm. Số dư còn lại: {records[index]['current_points']} điểm.")
                break


def appeal_score(records):
    student_id = input("Nhập mã học viên cần phúc khảo: ").strip().upper()
    index = find_student(records, student_id)

    if index == -1:
        print("Không tìm thấy hồ sơ học viên!")
        return

    while True:
        points_str = input("Nhập số điểm hoàn lại: ")
        if validate_positive_int(points_str) == False:
            print("Vui lòng nhập số nguyên dương!")
        else:
            points = int(points_str)
            if points > records[index]["spent_points"]:
                print("Không thể hoàn số điểm lớn hơn tổng điểm đã tiêu!")
            else:
                records[index]["current_points"] = records[index]["current_points"] + points
                records[index]["spent_points"] = records[index]["spent_points"] - points
                records[index]["refunded_points"] = records[index]["refunded_points"] + points
                print(f">> Hoàn điểm thành công! '{records[index]['name']}' được cộng lại {points} điểm.")
                break


def activate_multiplier(records):
    student_id = input("Nhập mã học viên nhận hệ số: ").strip().upper()
    index = find_student(records, student_id)

    if index == -1:
        print("Không tìm thấy hồ sơ học viên!")
        return

    while True:
        multiplier_str = input("Nhập hệ số nhân mới (1.0 - 3.0): ")
        if validate_multiplier(multiplier_str) == False:
            print("Hệ số nhân không hợp lệ. Chỉ chấp nhận số từ 1.0 đến 3.0!")
        else:
            records[index]["multiplier"] = float(multiplier_str)
            print(f">> Đã kích hoạt hệ số x{float(multiplier_str)} cho học viên '{records[index]['name']}'.")
            break


def grade_assignment(records):
    student_id = input("Nhập mã học viên vừa nộp bài: ").strip().upper()
    index = find_student(records, student_id)

    if index == -1:
        print("Không tìm thấy hồ sơ học viên!")
        return

    while True:
        points_str = input("Nhập số điểm gốc đạt được: ")
        if validate_positive_int(points_str) == False:
            print("Vui lòng nhập số nguyên dương!")
        else:
            base_points = int(points_str)
            multiplier = records[index]["multiplier"]
            actual_points = base_points * multiplier
            records[index]["current_points"] = records[index]["current_points"] + actual_points
            print(f">> Hệ số hiện tại của '{records[index]['name']}' là x{multiplier}. Điểm thực nhận: {actual_points}.")
            print(f">> Đã cộng {actual_points} điểm vào tài khoản!")
            break


print("===== HỆ THỐNG NGÂN HÀNG ĐIỂM SỐ RIKKEI ACADEMY =====")

while True:
    print("\n1. Hiển thị sao kê điểm số")
    print("2. Đổi điểm lấy phần thưởng")
    print("3. Phúc khảo bài thi (Hoàn điểm)")
    print("4. Kích hoạt (Hệ số nhân điểm)")
    print("5. Chấm bài (thêm điểm)")
    print("6. Thoát chương trình")
    print("=====================================================")

    choice = input("Chọn chức năng (1-6): ")

    if choice == "1":
        display_statements(student_records)
    elif choice == "2":
        redeem_rewards(student_records)
    elif choice == "3":
        appeal_score(student_records)
    elif choice == "4":
        activate_multiplier(student_records)
    elif choice == "5":
        grade_assignment(student_records)
    elif choice == "6":
        print("Cảm ơn bạn đã sử dụng hệ thống!")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")