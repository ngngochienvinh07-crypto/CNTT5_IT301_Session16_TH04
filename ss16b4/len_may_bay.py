"""Thứ tự lên máy bay của Vietjet Air: theo nhóm ưu tiên, rồi hàng ghế từ cuối máy bay lên."""

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]


def make_passengers():
    """Có sẵn. Dữ liệu mẫu: list hành khách [mã vé, nhóm, ghế] theo thứ tự check-in."""
    return [["VJ1001", "Thường", "12C"], ["VJ1002", "SkyBoss", "2A"], ["VJ1003", "Thường", "31F"],
            ["VJ1004", "Hỗ trợ đặc biệt", "18B"], ["VJ1005", "Thường", "31A"], ["VJ1006", "SkyBoss", "1C"]]


def parse_seat(text):
    """Ghế dạng <hàng 1-40><chữ A-F>, ví dụ 31F; trả (hàng, chữ); sai thì ValueError."""
    value = text.strip().upper()
    if len(value) < 2 or value[-1] not in "ABCDEF" or not value[:-1].isdigit():
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    row = int(value[:-1])
    if not 1 <= row <= 40:
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    return row, value[-1]


def group_rank(name):
    """Hạng của nhóm (0, 1, 2), không phân biệt hoa thường; sai thì ValueError."""
    normalized = name.strip().casefold()
    for rank, group in enumerate(GROUPS):
        if group.casefold() == normalized:
            return rank
    raise ValueError("Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường")


def check_in(passengers, ticket, group, seat):
    """Thêm hành khách; trả mã vé đã viết hoa."""
    ticket_id = ticket.strip().upper()
    if len(ticket_id) != 6 or not ticket_id.startswith("VJ") or not ticket_id[2:].isdigit():
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")
    rank = group_rank(group)
    normalized_group = GROUPS[rank]
    row, letter = parse_seat(seat)
    normalized_seat = f"{row}{letter}"
    for passenger in passengers:
        if passenger[0] == ticket_id:
            raise ValueError(f"Hành khách đã check-in: {ticket_id}")
    for passenger in passengers:
        if passenger[2] == normalized_seat:
            raise ValueError(f"Ghế {normalized_seat} đã có người")
    passengers.append([ticket_id, normalized_group, normalized_seat])
    return ticket_id


def boarding_order(passengers):
    """List MỚI theo thứ tự lên máy bay; Insertion sort, không sửa passengers."""
    result = [passenger[:] for passenger in passengers]

    def key(passenger):
        rank = group_rank(passenger[1])
        row, letter = parse_seat(passenger[2])
        return rank, -row, letter

    for i in range(1, len(result)):
        current = result[i]
        current_key = key(current)
        j = i - 1
        while j >= 0 and key(result[j]) > current_key:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = current
    return result


def board(passengers, k_text):
    """Mời k khách đầu theo thứ tự lên máy bay (k từ 1 đến số khách đang chờ); xóa họ khỏi danh sách; trả list mã vé."""
    try:
        count = int(k_text.strip())
    except (ValueError, AttributeError):
        raise ValueError(f"Số khách phải từ 1 đến {min(4, len(passengers))}") from None
    maximum = min(4, len(passengers))
    if not 1 <= count <= maximum:
        raise ValueError(f"Số khách phải từ 1 đến {maximum}")
    ordered = boarding_order(passengers)
    chosen = ordered[:count]
    selected_ids = {passenger[0] for passenger in chosen}
    passengers[:] = [passenger for passenger in passengers if passenger[0] not in selected_ids]
    return [passenger[0] for passenger in chosen]
