"""Nhập lô mã đơn Ahamove bằng bảng băm."""


def make_stock():
    """Có sẵn. Các mã đơn đã có trong hệ thống (list theo thứ tự nhập)."""
    return ["AH000101", "AH000102", "AH000105", "AH000109", "AH000112"]


def normalize(text):
    """Có sẵn. Chuẩn hóa mã đơn và kiểm tra định dạng AH + 6 chữ số."""
    code = text.strip().upper()
    if len(code) != 8 or code[:2] != "AH" or not code[2:].isdigit():
        raise ValueError("Mã đơn không hợp lệ: " + text.strip())
    return code


def parse_batch(text):
    """Tách lô, bỏ phần tử rỗng, chuẩn hóa từng mã và giữ nguyên mã lặp."""
    codes = []
    for item in text.split(","):
        item = item.strip()
        if item:
            codes.append(normalize(item))
    if not codes:
        raise ValueError("Lô không có mã nào")
    return codes


def first_duplicate(codes):
    """Trả vị trí lần đầu và lần lặp đầu tiên; không lặp trả None."""
    seen = {}
    for index, code in enumerate(codes, 1):
        if code in seen:
            return seen[code], index
        seen[code] = index
    return None


def import_batch(stock, known, codes):
    """Thêm mã mới theo thứ tự; trả số đã thêm và danh sách mã bị bỏ."""
    added = 0
    skipped = []
    for code in codes:
        if code in known:
            skipped.append(code)
        else:
            stock.append(code)
            known.add(code)
            added += 1
    return added, skipped


def position_of(positions, text):
    """Tra vị trí mã bằng từ điển, không duyệt danh sách."""
    code = normalize(text)
    return positions.get(code)
