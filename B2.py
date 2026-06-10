"""
PHÂN TÍCH LỖI (CODE REVIEW)

1. Giải thích lỗi IndexError: tuple index out of range

- Levi có dữ liệu:
    ("Levi", 120, 2500)
  Tuple có 3 phần tử nên:
    p[0] -> "Levi"
    p[1] -> 120
    p[2] -> 2500
  Chương trình chạy bình thường.

- SofM có dữ liệu:
    ("SofM", 150)
  Tuple chỉ có 2 phần tử:
    p[0] -> "SofM"
    p[1] -> 150

- Khi chương trình truy cập:
    p[2]
  thì phần tử thứ 3 không tồn tại.

- Python phát sinh lỗi:
    IndexError: tuple index out of range

- Do không có try-except nên chương trình dừng ngay lập tức.

2. Nếu sửa SofM thành:
    ("SofM", 150, 2800)

- Chương trình sẽ tiếp tục xử lý đến:
    ("Optimus", 100, "N/A")

- Tại dòng:
    int(mmr)

- Python thực hiện:
    int("N/A")

- Chuỗi "N/A" không thể chuyển thành số nguyên.

- Chương trình phát sinh:
    ValueError

- Thông báo thường gặp:
    ValueError: invalid literal for int() with base 10: 'N/A'

3. Kỹ năng Debug

Nếu thêm:

    print("Đang xử lý:", p)

ngay dưới vòng lặp:

    for p in ds:

thì trước khi chương trình sập ta sẽ biết chính xác
bản ghi nào đang được xử lý.

Ví dụ:

    Đang xử lý: ('Levi', 120, 2500)
    Đang xử lý: ('SofM', 150)

Sau đó chương trình báo lỗi.

Nhờ vậy có thể nhanh chóng xác định dữ liệu của SofM là nguyên nhân gây lỗi.

4. Đánh giá tên biến theo chuẩn Clean Code

- ds -> player_records
- p  -> record
- t  -> name
- m  -> matches
- r  -> mmr
- b  -> bonus

Các tên mới giúp code dễ đọc, dễ bảo trì và tự mô tả ý nghĩa.
"""
# Dữ liệu từ API: (Tên, Số trận, MMR)
data = [
    ("Levi", 120, 2500),      # Dữ liệu chuẩn
    ("SofM", 150),            # Lỗi API: Bị thiếu mất trường MMR
    ("Optimus", 100, "N/A")   # Lỗi dữ liệu: Điểm MMR bị ghi chữ "N/A"
]

def calculate_bonus(matches, mmr):
    """
    Hàm tính tiền thưởng RP.
    Công thức:
        bonus = (matches * 10) + (mmr * 0.5)
    """
    return (matches * 10) + (mmr * 0.5)

def process_bonus(player_records):
    print("--- BẢNG TÍNH THƯỞNG RP ---")

    for record in player_records:

        try:
            name = record[0]
            matches = record[1]
            mmr = record[2]

            bonus = calculate_bonus(matches, int(mmr))

            print(f"Tuyển thủ {name} nhận được {bonus} RP")

        except IndexError:
            name = record[0]
            print(f"{name}: Lỗi - Hồ sơ bị thiếu thông tin!")
            continue

        except ValueError:
            name = record[0]
            print(f"{name}: Lỗi - Dữ liệu MMR không hợp lệ!")
            continue

# Chạy hệ thống
process_bonus(data)