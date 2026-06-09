available_seats = 50
flight_revenue = 0.0

BASE_PRICE = 2000.0
MAX_SEATS = 50

menu = """
============= SKYBOOKING SYSTEM =============
1. Đặt vé máy bay
2. Hủy vé & Hoàn tiền
3. Xem tình trạng chuyến bay
4. Đóng hệ thống
=============================================
"""


def calculate_total_cost(ticket_quantity, ticket_class):
    """
    Parameters:
        ticket_quantity (int)
        ticket_class (int)

    Returns:
        float
    """

    if ticket_class == 1:
        price = BASE_PRICE
    else:
        price = BASE_PRICE * 1.5

    total = price * ticket_quantity
    total += total * 0.05

    return total


def book_tickets(ticket_quantity, total_cost):
    global available_seats
    global flight_revenue

    if ticket_quantity > available_seats:
        print(f"Rất tiếc, chuyến bay chỉ còn {available_seats} chỗ trống.")
        return

    available_seats -= ticket_quantity
    flight_revenue += total_cost

    print("Đặt vé thành công!")
    print(f"Ghế trống còn lại: {available_seats}")


def cancel_tickets(ticket_quantity):
    global available_seats
    global flight_revenue

    if available_seats + ticket_quantity > MAX_SEATS:
        print("Lỗi: Số lượng vé hủy vượt quá số vé đã bán ra.")
        return None

    refund = ticket_quantity * BASE_PRICE * 0.8

    available_seats += ticket_quantity
    flight_revenue -= refund

    return refund


def display_flight_status():
    """
    Hiển thị báo cáo chuyến bay:
    - Sức chứa tối đa
    - Ghế đã đặt
    - Ghế trống
    - Tổng doanh thu
    """

    booked_seats = MAX_SEATS - available_seats

    print("\n--- TÌNH TRẠNG CHUYẾN BAY VN2026 ---")
    print(f"Sức chứa tối đa: {MAX_SEATS}")
    print(f"Ghế đã đặt: {booked_seats}")
    print(f"Ghế trống: {available_seats}")
    print(f"Tổng doanh thu hiện tại: ${flight_revenue:.2f}")


def main():
    while True:
        print(menu)

        choice = input("Chọn chức năng (1-4): ")

        if choice == "1":
            print("\n--- ĐẶT VÉ MÁY BAY ---")

            quantity = int(input("Nhập số lượng vé: "))

            if quantity <= 0:
                print("Số lượng vé phải lớn hơn 0!")
                continue

            ticket_class = int(
                input("Chọn hạng vé (1: Economy, 2: Business): ")
            )

            if ticket_class not in [1, 2]:
                print("Hạng vé không hợp lệ!")
                continue

            total_cost = calculate_total_cost(
                quantity,
                ticket_class
            )

            book_tickets(quantity, total_cost)

            print(f"Tổng thanh toán: ${total_cost:.2f}")

        elif choice == "2":
            print("\n--- HỦY VÉ & HOÀN TIỀN ---")

            quantity = int(
                input("Nhập số lượng vé muốn hủy: ")
            )

            if quantity <= 0:
                print("Số lượng vé phải lớn hơn 0!")
                continue

            refund = cancel_tickets(quantity)

            if refund is not None:
                print(
                    f"Hủy vé thành công. "
                    f"Hệ thống đã hoàn lại: ${refund:.2f}"
                )
                print(
                    f"Ghế trống hiện tại: {available_seats}"
                )

        elif choice == "3":
            display_flight_status()

        elif choice == "4":
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break

        else:
            print("Lựa chọn không hợp lệ!")


main()