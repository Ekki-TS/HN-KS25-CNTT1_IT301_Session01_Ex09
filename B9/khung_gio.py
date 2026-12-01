"""Tìm khung giờ cao điểm đặt hàng của gian hàng."""

DIGITS = "0123456789"

def parse_hour(text):
    """Trả về giờ (số nguyên 0..23) của chuỗi thời điểm dạng "HH:MM", hoặc None nếu chuỗi không hợp lệ (xem đề, mục 2.1)."""
    text = text.strip()
    if len(text) != 5 or text[2] != ":":
        return None
    for char in text[:2] + text[3:]:
        if char not in DIGITS:
            return None
    hour = int(text[:2])
    minute = int(text[3:])
    if hour > 23 or minute > 59:
        return None
    return hour


def count_by_hour(time):
    """Trả về (list 24 số đếm đơn theo giờ, số dòng không hợp lệ) (xem đề, mục 2.2)."""
    counts = [0] * 24
    invalid = 0
    for text in time:
        hour = parse_hour(text)
        if hour is None:
            invalid += 1
        else:
            counts[hour] += 1
    return counts, invalid


def peak_hour_message(time):
    """Trả về thông báo khung giờ cao điểm (xem đề, mục 2.3)."""
    counts, invalid = count_by_hour(time)
    peak = 0
    for hour in range(1, 24):
        if counts[hour] > counts[peak]:
            peak = hour
    if counts[peak] == 0:
        return f"Chưa có đơn hàng hợp lệ. Bỏ qua {invalid} dòng lỗi."
    return (f"Giờ cao điểm: {peak:02d}:00 - {peak:02d}:59 ({counts[peak]} đơn). Bỏ qua {invalid} dòng lỗi.")


if __name__ == "__main__":
    times = ["20:15", " 09:05 ", "20:47", "13:30", "24:10", "21:02", "07:60", "20:00", "9:05"]
    print("parse_hour(\" 09:05 \"):", parse_hour(" 09:05 "), "| parse_hour(\"24:10\"):", parse_hour("24:10"))
    counts, invalid = count_by_hour(times)
    print(f"Số đơn lúc 20 giờ: {counts[20]} | số dòng lỗi: {invalid}")
    print(peak_hour_message(times))
    print(peak_hour_message(["13:10", "08:00", "13:55", "08:30"]))
    print(peak_hour_message(["00:00", "00:59", "08:15"]))
    print(peak_hour_message(["ab:cd", ""]))
    print(peak_hour_message([]))