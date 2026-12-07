"""Nghiệp vụ danh sách đơn giao trong ngày của bưu cục Giao Hàng Tiết Kiệm (GHTK).

Mỗi đơn là một list: [mã đơn, người nhận, quận, tiền thu hộ (đồng)].
"""

SAMPLE_ORDERS = [
    ["GH1001", "Nguyễn Văn An", "Cầu Giấy", 350000],
    ["GH1002", "Trần Thị Bình", "Đống Đa", 0],
    ["GH1003", "Lê Minh Châu", "Hà Đông", 1250000],
    ["GH1004", "Phạm Thu Dung", "Cầu Giấy", 89000],
    ["GH1005", "Hoàng Văn Em", "Thanh Xuân", 460000],
]


def make_orders():
    """Có sẵn. Trả về bản sao danh sách đơn mẫu (sửa bản sao không làm đổi SAMPLE_ORDERS)."""
    return [order[:] for order in SAMPLE_ORDERS]


def money(amount):
    return f"{amount:,}".replace(",", ".") + "đ"


def format_order(order):
    """Có sẵn. Một dòng mô tả đơn: "GH1001 | Nguyễn Văn An | Cầu Giấy | 350.000đ"."""
    return f"{order[0]} | {order[1]} | {order[2]} | {money(order[3])}"


def total_cod(orders):
    """Trả về bộ (số đơn, tổng tiền thu hộ)."""
    total_money = 0
    count_order = len(orders)
    for order in orders:
        total_money += order[3]
    return count_order,total_money

def find_order(orders, code):
    """Tìm đơn theo mã (không phân biệt hoa thường, bỏ khoảng trắng hai đầu).
    Trả về bộ (đơn tìm thấy hoặc None, số lần so sánh mã)."""
    steps = 0
    for order in orders:
        steps += 1
        if order[0].strip().upper() == code.upper().strip():
            return (order,steps)
    return (None,steps)




def add_order(orders, code, name, district, cod_text):
    """Thêm đơn vào cuối danh sách và trả về đơn mới. Dữ liệu sai báo ValueError (danh sách giữ nguyên):
    "Mã đơn không được để trống", "Mã đơn <MÃ> đã tồn tại", "Người nhận không được để trống",
    "Quận không được để trống", "Tiền thu hộ phải là số nguyên không âm"."""
    if not code.strip():
        raise ValueError('Mã đơn không được để trống')
    duplicate_code = [order[0]  for order in orders if order[0].strip().upper() == code.upper().strip()]
    if duplicate_code:
        raise ValueError (f'Mã đơn {duplicate_code[0]} đã tồn tại')
    if not name.strip():
        raise ValueError('Người nhận không được để trống')
    if not district.strip():
        raise ValueError('Quận không được để trống')
    try:
        cod = int(cod_text.strip())
    except ValueError:
        raise ValueError("Tiền thu hộ phải là số nguyên không âm")

    if cod < 0:
        raise ValueError("Tiền thu hộ phải là số nguyên không âm")

    code = code.strip().upper()
    name = name.strip().title()
    district = district.title().strip()
    cod_text = int(cod_text.strip())
    new_order = [code,name,district,cod_text]
    orders.append(new_order)
    return new_order

def count_by_district(orders, district):
    """Số đơn của một quận (không phân biệt hoa thường, bỏ khoảng trắng hai đầu)."""
    total_order = sum([1 for order in orders if order[2].upper().strip() == district.upper().strip()])
    return total_order
