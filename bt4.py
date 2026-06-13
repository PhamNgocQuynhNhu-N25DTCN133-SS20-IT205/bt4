import logging
import sys
import unittest

"""
PART 1: PHÂN TÍCH THIẾT KẾ HỆ THỐNG (ROSTER MANAGEMENT ARCHITECTURE)

1. REFACTORING PLAN (CLEAN CODE & PEP 8):
- Đặt tên biến/hàm theo chuẩn snake_case tường minh (thay cho ds, p, l cũ).
- Tách biệt mã nguồn thành các hàm đơn nhiệm (Single Responsibility Principle).
- Sử dụng Docstrings cho tất cả các hàm để mô tả nghiệp vụ.

2. LOGGING STRATEGY:
- Tên file log: roster_app.log
- Định dạng format log: [%(asctime)s] - [%(levelname)s] - %(message)s

3. PHÂN TÍCH HÀM update_player_status(roster_list):
- Input: roster_list (list of dict) - Danh sách thông tin các tuyển thủ.
- Output: Cập nhật trực tiếp (In-place) thuộc tính lương hoặc trạng thái của tuyển thủ được chỉ định trong danh sách.
- Exceptions: 
  + ValueError: Xử lý khi người dùng nhập chữ hoặc số âm vào ô lương.
  + IndexError/KeyError: Đảm bảo kiểm tra dữ liệu đầu vào.
- Pseudocode:
  Nhập player_id -> upper().strip()
  Tìm player trong roster_list:
    Nếu không tìm thấy -> Ghi log WARNING -> Kết thúc hàm.
    Nếu tìm thấy -> Hiển thị thông tin hiện tại -> Cho chọn (1. Lương, 2. Trạng thái)
      Lựa chọn 1: Vòng lặp Nhập lương mới -> Ép kiểu float -> Nếu lương <= 0 yêu cầu nhập lại -> Cập nhật -> Ghi log INFO.
      Lựa chọn 2: Cho chọn trạng thái (1. Active, 2. Benched) -> Cập nhật -> Ghi log INFO.
"""

logging.basicConfig(
    level=logging.INFO,
    format='[%(asctime)s] - [%(levelname)s] - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
    handlers=[
        logging.FileHandler("roster_app.log", encoding="utf-8"),
        logging.StreamHandler(sys.stdout)
    ]
)

roster = [
    {"player_id": "P01", "name": "Faker", "role": "Mid Lane", "salary": 5000.0, "status": "Active"},
    {"player_id": "P02", "name": "Oner", "role": "Jungle", "salary": 3500.0, "status": "Active"},
    {"player_id": "P03", "name": "Ruler", "role": "ADC", "salary": 6000.0, "status": "Benched"}
]

def calculate_actual_pay(player: dict) -> float:
    status = player.get("status", "Unknown")
    salary = player.get("salary")
    if salary is None:
        raise KeyError("salary")
    if status == "Active":
        return float(salary)
    elif status == "Benched":
        return float(salary) * 0.5
    return 0.0

def display_roster(roster_list: list):
    logging.info("Coach viewed the team roster.")
    if not roster_list:
        print("\nĐội hình hiện đang trống.")
        return
    print("\n--- ĐỘI HÌNH RIKKEI ESPORTS ---")
    print(f"{'ID':<8} | {'Tên tuyển thủ':<20} | {'Vị trí':<15} | {'Lương':<12} | {'Trạng thái'}")
    print("-" * 70)
    for p in roster_list:
        p_id = p.get("player_id", "N/A")
        name = p.get("name", "N/A")
        role = p.get("role", "N/A")
        salary = p.get("salary", 0.0)
        status = p.get("status", "Unknown")
        display_name = f"{name} [DỰ BỊ]" if status == "Benched" else name
        print(f"{p_id:<8} | {display_name:<20} | {role:<15} | {salary:<12,.1f} | {status}")

def sign_player(roster_list: list):
    print("\n--- CHIÊU MỘ TUYỂN THỦ MỚI ---")
    player_id = input("Nhập mã tuyển thủ: ").strip().upper()
    if not player_id:
        print("Mã tuyển thủ không được trống.")
        return
    for p in roster_list:
        if p.get("player_id") == player_id:
            print(f"Lỗi: Mã tuyển thủ {player_id} đã tồn tại.")
            logging.warning(f"Failed to sign player - Duplicate player ID {player_id}")
            return
    name = input("Nhập tên tuyển thủ: ").strip()
    role = input("Nhập vị trí thi đấu: ").strip()
    while True:
        try:
            salary_input = input("Nhập mức lương hàng tháng: ").strip()
            salary = float(salary_input)
            if salary <= 0:
                print("Lương phải là số dương. Vui lòng nhập lại.")
                continue
            break
        except ValueError:
            print("Lương phải là số. Vui lòng nhập lại.")
            logging.warning("Failed to sign player - Invalid salary input")
    new_player = {"player_id": player_id, "name": name, "role": role, "salary": salary, "status": "Active"}
    roster_list.append(new_player)
    print(f"Thành công: Đã chiêu mộ tuyển thủ {name}.")
    logging.info(f"Signed new player {name} with salary {salary}")

def update_player_status(roster_list: list):
    print("\n--- CẬP NHẬT LƯƠNG & TRẠNG THÁI THI ĐẤU ---")
    player_id = input("Nhập mã tuyển thủ cần cập nhật: ").strip().upper()
    target_player = None
    for p in roster_list:
        if p.get("player_id") == player_id:
            target_player = p
            break
    if not target_player:
        print(f"Không tìm thấy tuyển thủ mang mã {player_id}.")
        logging.warning(f"Failed to update player - Player ID {player_id} not found")
        return
    print(f"\nTuyển thủ: {target_player.get('name')}\nVị trí: {target_player.get('role')}\nLương hiện tại: {target_player.get('salary'):,}\nTrạng thái hiện tại: {target_player.get('status')}")
    print("Bạn muốn cập nhật:\n1. Cập nhật lương\n2. Cập nhật trạng thái thi đấu")
    choice = input("Chọn chức năng cập nhật (1-2): ").strip()
    if choice == "1":
        while True:
            try:
                new_salary_str = input("Nhập mức lương mới: ").strip()
                new_salary = float(new_salary_str)
                if new_salary <= 0:
                    print("Lương phải là số dương. Vui lòng nhập lại.")
                    continue
                old_salary = target_player["salary"]
                target_player["salary"] = new_salary
                print(f"Thành công: Đã cập nhật lương cho tuyển thủ {player_id}.")
                logging.info(f"Updated player {player_id} salary from {old_salary} to {new_salary}")
                break
            except ValueError:
                print("Lương không hợp lệ. Vui lòng nhập số.")
    elif choice == "2":
        print("Chọn trạng thái mới:\n1. Active\n2. Benched")
        st_choice = input("Nhập lựa chọn trạng thái (1-2): ").strip()
        old_status = target_player.get("status", "Unknown")
        if st_choice == "1":
            target_player["status"] = "Active"
        elif st_choice == "2":
            target_player["status"] = "Benched"
        else:
            print("Lựa chọn không hợp lệ.")
            return
        print(f"Thành công: Đã cập nhật trạng thái cho tuyển thủ {player_id}.")
        logging.info(f"Updated player {player_id} status from {old_status} to {target_player['status']}")

def generate_payroll_report(roster_list: list):
    print("\n--- BÁO CÁO QUỸ LƯƠNG HÀNG THÁNG ---")
    if not roster_list:
        print("Đội hình hiện đang trống. Tổng quỹ lương: 0.0")
        return
    print(f"{'ID':<8} | {'Tên tuyển thủ':<15} | {'Trạng thái':<10} | {'Lương gốc':<12} | {'Lương thực nhận'}")
    print("-" * 70)
    total_payroll = 0.0
    for p in roster_list:
        try:
            actual_pay = calculate_actual_pay(p)
            print(f"{p.get('player_id', 'N/A'):<8} | {p.get('name', 'N/A'):<15} | {p.get('status', 'Unknown'):<10} | {p.get('salary', 0.0):<12,.1f} | {actual_pay:,.1f}")
            total_payroll += actual_pay
        except KeyError as e:
            print("Lỗi: Một tuyển thủ đang bị thiếu dữ liệu.")
            print("-" * 70)
            print("Tổng quỹ lương hàng tháng: 0.0")
            logging.error(f"Missing key while generating payroll report: {e}")
            return
    print("-" * 70)
    print(f"Tổng quỹ lương hàng tháng: {total_payroll:,.1f}")
    logging.info(f"Generated monthly payroll report. Total: {total_payroll}")

def run_menu():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ ĐỘI HÌNH RIKKEI ESPORTS =====")
        print("1. Xem đội hình thi đấu hiện tại")
        print("2. Chiêu mộ tuyển thủ mới")
        print("3. Cập nhật lương & Trạng thái thi đấu")
        print("4. Báo cáo quỹ lương hàng tháng")
        print("5. Thoát hệ thống")
        print("==================================================")
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            display_roster(roster)
        elif choice == "2":
            sign_player(roster)
        elif choice == "3":
            update_player_status(roster)
        elif choice == "4":
            generate_payroll_report(roster)
        elif choice == "5":
            logging.info("System shutting down. Program closed.")
            break
        else:
            print("Lựa chọn không hợp lệ!")

class TestRosterLogic(unittest.TestCase):
    def test_active_player_pay(self):
        player_active = {"player_id": "P01", "name": "Faker", "salary": 5000.0, "status": "Active"}
        self.assertEqual(calculate_actual_pay(player_active), 5000.0)

    def test_benched_player_pay(self):
        player_benched = {"player_id": "P03", "name": "Ruler", "salary": 6000.0, "status": "Benched"}
        self.assertEqual(calculate_actual_pay(player_benched), 3000.0)

if __name__ == "__main__":
    suite = unittest.TestLoader().loadTestsFromTestCase(TestRosterLogic)
    runner = unittest.TextTestRunner(verbosity=0)
    test_result = runner.run(suite)
    if test_result.wasSuccessful():
        run_menu()












