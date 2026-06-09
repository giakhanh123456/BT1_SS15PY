inventory_stock = 100
total_revenue = 0.0

def print_menu():
    print('''
========== TECHSTORE MANAGEMENT SYSTEM ==========
1. Nhập thêm hàng vào kho
2. Bán hàng (Tính toán hóa đơn)
3. Xem báo cáo tổng quan
4. Thoát chương trình
=================================================''')

def add_stock(amount):
    global inventory_stock
    inventory_stock += amount
    print(f"Đã nhập thành công {amount} sản phẩm.")
    print(f"Tồn kho hiện tại: {inventory_stock}")

def calculate_final_price(quantity, price):
    subtotal = quantity * price
    discount = 0.0
    if subtotal >= 1000:
        discount = subtotal * 0.1
    discounted_price = subtotal - discount
    vat = discounted_price * 0.08
    final_total = discounted_price + vat
    print("-> Hóa đơn chi tiết:")
    print(f"Số lượng: {quantity} | Đơn giá: ${price:.1f}")
    print(f"Tạm tính: ${subtotal:.1f}")
    print(f"Giảm giá (10%): ${discount:.1f}")
    print(f"Thuế VAT (8%): ${vat:.1f}")
    print(f"Tổng thanh toán: ${final_total:.1f}")
    return final_total

def process_sale():
    global inventory_stock
    global total_revenue
    try:
        quantity_input = int(input("Nhập số lượng mua: "))
        if quantity_input <= 0:
            print("Dữ liệu nhập vào phải lớn hơn 0.")
            return
        price_input = float(input("Nhập đơn giá ($): "))
        if price_input <= 0:
            print("Dữ liệu nhập vào phải lớn hơn 0.")
            return
    except ValueError:
        print("Lỗi: Vui lòng nhập đúng kiểu dữ liệu số.")
        return
    if quantity_input > inventory_stock:
        print(f"Lỗi: Không đủ hàng trong kho. Tồn kho hiện tại chỉ còn {inventory_stock}.")
        return
    final_bill = calculate_final_price(quantity_input, price_input)
    inventory_stock -= quantity_input
    total_revenue += final_bill
    print("Đã bán thành công!")

def print_report():
    print("--- BÁO CÁO KINH DOANH ---")
    print(f"Tồn kho hiện tại: {inventory_stock} sản phẩm")
    print(f"Tổng doanh thu: ${total_revenue:.1f}")

def main():
    while True:
        print_menu()
        choice = input("Chọn chức năng (1-4): ").strip()
        if choice == "1":
            print("--- NHẬP HÀNG ---")
            try:
                amount_input = int(input("Nhập số lượng sản phẩm muốn thêm: "))
                if amount_input <= 0:
                    print("Dữ liệu nhập vào phải lớn hơn 0.")
                    continue
                add_stock(amount_input)
            except ValueError:
                print("Lỗi: Số lượng sản phẩm nhập kho phải là số nguyên.")
        elif choice == "2":
            print("--- BÁN HÀNG ---")
            process_sale()
        elif choice == "3":
            print_report()
        elif choice == "4":
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

main()