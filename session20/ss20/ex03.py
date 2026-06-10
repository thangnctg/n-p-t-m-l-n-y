import logging
import sys

logging.basicConfig(
    filename="tournament_app.log",
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

def display_matches(match_list):
    """
    Hiển thị danh sách các trận đấu dưới dạng bảng.
    
    Args:
        match_list (list): Danh sách các dictionary chứa thông tin trận đấu.
    """
    logging.info("User viewed the match list.")
    
    if not match_list:
        print("Hiện chưa có trận đấu nào trong hệ thống.")
        return

    print("\n--- LỊCH THI ĐẤU & KẾT QUẢ ---")
    print(f"{'Mã trận':<10} | {'Đội A':<15} | {'Đội B':<15} | {'Tỷ số':<7} | Trạng thái")
    print("-" * 70)
    
    for match in match_list:
        try:
            match_id = match["match_id"]
            team_a = match["team_a"]
            team_b = match["team_b"]
            score_a = match["score_a"]
            score_b = match["score_b"]
            status = match["status"]
            print(f"{match_id:<10} | {team_a:<15} | {team_b:<15} | {score_a}-{score_b:<5} | {status}")
        except KeyError as error:
            logging.error(f"Missing key in match dictionary: {error}")
            print(f"[Lỗi]: Dữ liệu trận đấu không đầy đủ thông tin trường {error}.")

def add_match(match_list):
    """
    Thêm một trận đấu mới vào danh sách giải đấu.
    
    Args:
        match_list (list): Danh sách các dictionary chứa thông tin trận đấu.
    """
    print("\n--- THÊM TRẬN ĐẤU MỚI ---")
    match_id = input("Nhập mã trận đấu: ").strip()
    
    if not match_id:
        print("Mã trận đấu không được để trống.")
        logging.warning("User tried to add a match with empty match ID.")
        return

    for match in match_list:
        if match.get("match_id") == match_id:
            print(f"Lỗi: Mã trận đấu {match_id} đã tồn tại.")
            logging.warning(f"Match ID {match_id} already exists.")
            return

    team_a = input("Nhập tên Đội A: ").strip()
    if not team_a:
        print("Tên đội không được để trống.")
        logging.warning("User tried to add a match with empty team name.")
        return

    team_b = input("Nhập tên Đội B: ").strip()
    if not team_b:
        print("Tên đội không được để trống.")
        logging.warning("User tried to add a match with empty team name.")
        return

    new_match = {
        "match_id": match_id,
        "team_a": team_a,
        "team_b": team_b,
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    }
    match_list.append(new_match)
    print(f"\nThành công: Đã thêm trận đấu {match_id}.")
    logging.info(f"Match {match_id} added successfully")

def get_valid_score(team_label):
    """
    Yêu cầu người dùng nhập điểm số hợp lệ cho một đội.
    
    Args:
        team_label (str): Tên nhãn của đội cần nhập điểm (Ví dụ: "Đội A").
        
    Returns:
        int: Điểm số hợp lệ lớn hơn hoặc bằng 0.
    """
    while True:
        try:
            score_input = input(f"Nhập điểm {team_label}: ")
            score = int(score_input)
            if score < 0:
                print("Điểm số phải lớn hơn hoặc bằng 0.")
                logging.error(f"Negative score input detected: {score}")
                continue
            return score
        except ValueError as error:
            print("Điểm số phải là số nguyên. Vui lòng nhập lại.")
            logging.error(f"Invalid score input. Error: {error}")

def update_score(match_list):
    """
    Cập nhật tỷ số trận đấu dựa trên mã trận đấu được nhập.
    
    Args:
        match_list (list): Danh sách các dictionary chứa thông tin trận đấu.
    """
    print("\n--- CẬP NHẬT TỶ SỐ TRẬN ĐẤU ---")
    match_id = input("Nhập mã trận đấu cần cập nhật: ").strip()
    
    target_match = None
    for match in match_list:
        if match.get("match_id") == match_id:
            target_match = match
            break

    if not target_match:
        print(f"Không tìm thấy trận đấu mang mã {match_id}.")
        logging.warning(f"User tried to update non-existing match {match_id}")
        return

    print(f"\nTrận đấu: {target_match['team_a']} vs {target_match['team_b']} ({target_match['status']})")
    
    score_a = get_valid_score("Đội A")
    score_b = get_valid_score("Đội B")
    
    status = "Completed"
    if score_a == 0 and score_b == 0:
        confirmation = input("Tỷ số đang là 0-0. Trọng tài có xác nhận trận đã hoàn thành không? (y/n): ").strip().lower()
        if confirmation != 'y':
            status = "Pending"

    target_match["score_a"] = score_a
    target_match["score_b"] = score_b
    target_match["status"] = status
    
    print(f"\nThành công: Đã cập nhật tỷ số trận đấu {match_id}.")
    logging.info(f"Match {match_id} score updated successfully")

def determine_winner(match):
    """
    Xác định kết quả hoặc đội chiến thắng của một trận đấu.
    
    Args:
        match (dict): Dictionary chứa dữ liệu của trận đấu.
        
    Returns:
        str: Tên đội thắng, hoặc "Draw" nếu hòa, hoặc "Not Started" nếu trạng thái chưa hoàn thành.
    """
    if match.get("status") != "Completed":
        return "Not Started"
    
    score_a = match.get("score_a", 0)
    score_b = match.get("score_b", 0)
    
    if score_a > score_b:
        return match.get("team_a")
    elif score_b > score_a:
        return match.get("team_b")
    else:
        return "Draw"

def generate_report(match_list):
    """
    Xuất báo cáo thống kê các trận đấu đã hoàn thành lên màn hình.
    
    Args:
        match_list (list): Danh sách các dictionary chứa thông tin trận đấu.
    """
    print("\n--- BÁO CÁO THỐNG KÊ GIẢI ĐẤU ---")
    
    completed_count = 0
    for match in match_list:
        if match.get("status") == "Completed":
            match_id = match.get("match_id")
            team_a = match.get("team_a")
            team_b = match.get("team_b")
            score_a = match.get("score_a")
            score_b = match.get("score_b")
            result = determine_winner(match)
            
            print(f"{match_id}: {team_a} {score_a}-{score_b} {team_b} | Kết quả: {result}")
            completed_count += 1
            
    if completed_count == 0:
        print("Chưa có trận đấu nào hoàn thành.")
        
    print(f"Tổng số trận đã hoàn thành: {completed_count}")
    logging.info("User generated tournament report.")

def main():
    """
    Hàm khởi chạy chính của chương trình quản lý giải đấu, điều hướng menu lựa chọn.
    """
    matches = [
        {
            "match_id": "M01",
            "team_a": "T1",
            "team_b": "GenG",
            "score_a": 2,
            "score_b": 1,
            "status": "Completed"
        },
        {
            "match_id": "M02",
            "team_a": "JDG",
            "team_b": "BLG",
            "score_a": 0,
            "score_b": 0,
            "status": "Pending"
        }
    ]
    
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ GIẢI ĐẤU RIKKEI ESPORTS =====")
        print("1. Hiển thị lịch thi đấu & Kết quả")
        print("2. Thêm trận đấu mới")
        print("3. Cập nhật tỷ số trận đấu")
        print("4. Báo cáo thống kê")
        print("5. Thoát chương trình")
        print("==================================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == "1":
            display_matches(matches)
        elif choice == "2":
            add_match(matches)
        elif choice == "3":
            update_score(matches)
        elif choice == "4":
            generate_report(matches)
        elif choice == "5":
            print("Đang đóng hệ thống quản lý giải đấu...")
            logging.info("System closed down by user.")
            sys.exit()
        else:
            print("Lựa chọn không hợp lệ! Vui lòng chọn lại từ 1 đến 5.")
            logging.warning("Invalid menu choice selected")

if __name__ == "__main__":
    main()