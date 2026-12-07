"""Chương trình menu dòng lệnh cho bưu cục GHTK. Chạy: python main.py"""
from don_hang import make_orders, money, format_order, total_cod, find_order, add_order, count_by_district

orders = make_orders() 

def show_menu():

    """Có sẵn. In menu chính."""
    print()
    print("===== BƯU CỤC GHTK - ĐƠN GIAO TRONG NGÀY =====")
    print("1. Xem danh sách đơn và tổng tiền thu hộ")
    print("2. Thêm đơn mới")
    print("3. Tra cứu đơn theo mã")
    print("4. Đếm đơn theo quận")
    print("5. Thoát")



def show_orders(orders):
    if not orders:
        print("Danh sách đơn đang trống.")
        return
    for idx, order in enumerate(orders, start=1):
        print(f"{idx}. {format_order(order)}")
    count, total = total_cod(orders)
    print(f"Tổng số đơn: {count} | Tổng tiền thu hộ: {money(total)}")

def add_menu(orders):
    """Chức năng 2: hỏi mã, người nhận, quận, tiền thu hộ; in kết quả hoặc "Lỗi: <thông báo>"."""
    code = input("Nhập mã đơn: ")
    name = input("Nhập tên người nhận: ")
    district = input("Nhập quận: ")
    cod_text = input("Nhập tiền thu hộ: ")
    try:
        new_order = add_order(orders, code, name, district, cod_text)
        print(f"Đã thêm: {format_order(new_order)}")
    except ValueError as e:
        print(f"Lỗi: {e}")


def find_menu(orders):
    """Chức năng 3: hỏi mã đơn, in đơn tìm thấy hoặc thông báo không tìm thấy, kèm số mã đã so sánh."""
    code = input('Nhập mã cần tìm: ')
    order , steps = find_order(orders,code)
    if order is None:
        print(f'Không tìm thấy đơn hàng nào (so sánh {steps}) lần')
    else:    
        print(f'Chi tiết đơn hàng: {order} (so sánh {steps} lần)')



def district_menu(orders):
    """Chức năng 4: hỏi tên quận, in số đơn; tên trống in "Lỗi: Quận không được để trống"."""
    district = input('Tên quận cần tính số đơn: ')
    if not district.strip():
        print("Lỗi:Quận không được để trống.")
        return 
    result = count_by_district(orders,district)
    print(f'Số đơn của quận {district.strip()}: là {result}')


def main():
    

    while True:
        show_menu()
        choice = input("Nhập lựa chọn của bạn (1-5): ").strip()

        if choice == "1":
            show_orders(orders)
        elif choice == "2":
            add_menu(orders)
        elif choice == "3":
            find_menu(orders)
        elif choice == "4":
            district_menu(orders)
        elif choice == "5":
            print("Đã thoát chương trình. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ! Vui lòng nhập số từ 1 đến 5.")



if __name__ == "__main__":
    main()
