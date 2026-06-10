
player_stats = [
    ("Faker", "10", "2", "8"),
    ("ShowMaker", "15", "0", "10"),
    ("Chovy", "12", "ba", "5")
]

def calculate_kda(kills, deaths, assists):
    return (kills + assists) / deaths

def display_kda_ranking(player_stats):

    print("--- BẢNG XẾP HẠNG KDA ---")

    for player in player_stats:

        player_name = player[0]
        kills = player[1]
        deaths = player[2]
        assists = player[3]

        try:

            kills = int(kills)
            deaths = int(deaths)
            assists = int(assists)

            kda = calculate_kda(
                kills,
                deaths,
                assists
            )

            print(
                f"{player_name}: KDA = {kda:.2f}"
            )

        except ZeroDivisionError:

            print(
                f"{player_name}: KDA Hoàn hảo !"
            )
            continue

        except ValueError:

            print(
                f"{player_name}: Lỗi dữ liệu không hợp lệ!"
            )
            continue


display_kda_ranking(player_stats)


# phaan tichs

# ZeroDivisionError: division by zero xuất hiện vì ShowMaker có Deaths = 0, dẫn đến phép tính (15 + 10) / 0, mà Python không cho phép chia cho 0.
# Nếu xóa ShowMaker, khi xử lý Chovy sẽ gặp lỗi ValueError vì Python không thể chuyển chuỗi "ba" thành số nguyên bằng int("ba").
# Theo Clean Code nên đổi ds - player_stats, x - player, n - player_name, k - kills, d - deaths, a - assists để code tự mô tả ý nghĩa.
# Tách hàm calculate_kda(kills, deaths, assists) giúp tránh lặp lại công thức, dễ bảo trì, tái sử dụng và tuân thủ nguyên tắc DRY .