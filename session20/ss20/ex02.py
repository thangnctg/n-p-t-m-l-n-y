tournament_data = [
    ("Faker", "10", "2", "8"),
    ("ShowMaker", "15", "0", "10"),
    ("Chovy", "12", "ba", "5")
]

def calculate_kda(kills_str, deaths_str, assists_str):
    kills = int(kills_str)
    deaths = int(deaths_str)
    assists = int(assists_str)
    
    if deaths == 0:
        raise ZeroDivisionError
        
    return (kills + assists) / deaths

def process_tournament_stats(player_list):
    print("--- BẢNG XẾP HẠNG KDA ---")
    
    for player_stats in player_list:
        player_name = player_stats[0]
        kills_str = player_stats[1]
        deaths_str = player_stats[2]
        assists_str = player_stats[3]
        
        try:
            kda = calculate_kda(kills_str, deaths_str, assists_str)
            print(f"Tuyển thủ {player_name} có chỉ số KDA là: {kda}")
        except ZeroDivisionError:
            print(f"[{player_name}]: KDA Hoàn hảo (Perfect Game)!")
            continue
        except ValueError:
            print(f"[{player_name}]: Lỗi dữ liệu không hợp lệ!")
            continue

process_tournament_stats(tournament_data)