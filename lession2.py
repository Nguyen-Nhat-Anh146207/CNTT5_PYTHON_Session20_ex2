# Câu 1: Giải thích lỗi IndexError: tuple index out of range
# vì "SofM" có 2 phần tử còn  "Levi" có 3 phần tử
# do không có try...except, chương trình bị dừng ngay tại SofM
# Câu 2: Nếu sửa SofM thành dữ liệu hợp lệ thì Optimus gây lỗi gì?
# thì python không thể chuyển chuỗi thành số nguyên.
# Câu 3: Vai trò của lệnh Debug
# Chương trình xử lý Levi thành công
# Lỗi xảy ra khi xử lý SofM
# Có thể kiểm tra ngay dữ liệu SofM và phát hiện tuple
# Câu 4: Đánh giá về cách đặt tên biến ds, p, t, m, r, b
# Cách đặt tên biến không rõ ràng, không ý nghĩa

# Dữ liệu từ API: (Tên, Số trận, MMR)
player_records = [
    ("Levi", 120, 2500),
    ("SofM", 150),
    ("Optimus", 100, "N/A")
]


def calculate_bonus(matches, mmr):
    return (matches * 10) + (mmr * 0.5)


def process_rewards(player_records):
    print("--- BẢNG TÍNH THƯỞNG RP ---")

    for record in player_records:
        name = record[0]
        try:
            matches_player = record[1]
            mmr_player = int(record[2])
            score_player = calculate_bonus(matches_player, mmr_player )
            print(f"{name}: Nhận được {score_player} RP")
        except IndexError:
            print(f"{name}: Lỗi - Hồ sơ bị thiếu thông tin!")
            continue
        except ValueError:
            print(f"{name}: Lỗi - Dữ liệu MMR không hợp lệ!")
            continue

process_rewards(player_records)