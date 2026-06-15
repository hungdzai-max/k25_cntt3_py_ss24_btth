# 1. Định nghĩa Lớp (Class Drink) theo tư duy OOP
class Drink:
    def __init__(self, code, name, price):
        self.code = code
        self.name = name
        self.__price = price  # Thuộc tính ẩn (Private), không thể truy cập trực tiếp
        self.is_available = True  # Trạng thái mặc định là True (Đang bán)

    # Getter: Cho phép đọc giá bán an toàn từ bên ngoài thông qua @property
    @property
    def price(self):
        return self.__price

    # Setter: Kiểm tra điều kiện hợp lệ trước khi gán giá (Dùng cho chức năng mở rộng nếu có)
    @price.setter
    def price(self, new_price):
        if new_price > 0:
            self.__price = new_price
        else:
            print(" Giá bán phải lớn hơn 0!")

    # Method đổi trạng thái kinh doanh (Toggle)
    def toggle_available(self):
        self.is_available = not self.is_available


# 2. Khởi tạo dữ liệu mẫu ban đầu (Mock Data chứa các Object)
menu = [
    Drink("CF01", "Cà phê sữa", 35000),
    Drink("TS01", "Trà sữa matcha", 45000),
    Drink("TD01", "Trà đào cam sả", 40000)
]


# Chức năng 1: Xem danh sách đồ uống
def display_menu():
    print("\n--- DANH SÁCH ĐỒ UỐNG ---")
    print(f"{'Mã món':<7} | {'Tên món':<18} | {'Giá bán':<7} | Trạng thái")
    print("-" * 55)
    for drink in menu:
        # Lấy trạng thái hiển thị dạng chuỗi thay vì True/False
        status = "Đang bán" if drink.is_available else "Ngừng bán"
        # Truy cập giá bán thông qua property 'drink.price' thay vì 'drink.__price'
        print(f"{drink.code:<7} | {drink.name:<18} | {drink.price:<7} | {status}")
    print("-" * 55)


# Chức năng 2: Thêm đồ uống mới
def add_drink():
    code = input("Nhập mã món: ").strip()
    
    # Kiểm tra trùng mã món trong danh sách Object
    for drink in menu:
        if drink.code == code:
            print(" Mã món đã tồn tại trong hệ thống!")
            return

    name = input("Nhập tên món: ").strip()
    
    try:
        price = int(input("Nhập giá bán: ").strip())
    except ValueError:
        print(" Giá bán phải là một số nguyên hợp lệ!")
        return

    # Kiểm tra điều kiện giá bán hợp lệ
    if price <= 0:
        print(" Giá bán không hợp lệ! (Phải lớn hơn 0)")
        return

    # Tạo Object mới và thêm vào List menu
    new_drink = Drink(code, name, price)
    menu.append(new_drink)
    print(f" Thành công: Đã thêm món {name} vào thực đơn!")


# Chức năng 3: Cập nhật trạng thái kinh doanh
def update_status():
    code = input("Nhập mã món cần cập nhật: ").strip()
    
    # Tìm kiếm Object có mã trùng khớp
    for drink in menu:
        if drink.code == code:
            # Gọi hàm xử lý đảo trạng thái của chính Object đó
            drink.toggle_available()
            status = "Đang bán" if drink.is_available else "Ngừng bán"
            print(f" Đã cập nhật trạng thái món {drink.code}.")
            print(f"Trạng thái hiện tại: {status}")
            return
            
    print(" Không tìm thấy món có mã này!")


# Vòng lặp chính điều khiển chương trình
def main():
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE ===")
        print("1. Xem danh sách đồ uống")
        print("2. Thêm đồ uống mới")
        print("3. Cập nhật trạng thái kinh doanh")
        print("4. Thoát chương trình")
        print("==============================================")
        
        choice = input("Chọn chức năng (1-4): ").strip()
        
        if choice == "1":
            display_menu()
        elif choice == "2":
            add_drink()
        elif choice == "3":
            update_status()
        elif choice == "4":
            print("👋 Cảm ơn bạn đã sử dụng hệ thống quản lý thực đơn Rikkei Coffee!")
            break
        else:
            print("⚠️ Lựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 4.")


if __name__ == "__main__":
    main()
