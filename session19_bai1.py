player_stats = [
    ("Faker", "10", "2", "8"),
    ("ShowMaker", "15", "0", "10"),
    ("Chovy", "12", "ba", "5")
]

def calculate_kda(kills, deaths, assists):
    return (int(kills) + int(assists)) / int(deaths)

def display_kda_ranking(player_stats):
    print("BẢNG XẾP HẠNG KDA")

    for player_record in player_stats:
        name = player_record[0]
        kills = player_record[1]
        deaths = player_record[2]
        assists = player_record[3]

        try:
            kda = calculate_kda(kills, deaths, assists)
            print(f"{name}: KDA = {kda}")

        except ZeroDivisionError:
            print(f"{name}: KDA Hoàn hảo")
            continue

        except ValueError:
            print(f"{name}: dữ liệu không hợp lệ")
            continue

display_kda_ranking(player_stats)