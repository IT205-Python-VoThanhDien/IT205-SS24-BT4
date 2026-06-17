# --- THIẾT KẾ CLASS DRINK ---
class Drink:
    def __init__(self, code, name, price):
        self.code = code
        self.name = name
        # Đóng gói giá bán (không cho phép sửa trực tiếp)
        self.__price = price
        # Trạng thái kinh doanh mặc định là True (Đang bán)
        self.is_available = True

    # Sử dụng @property để lấy giá bán an toàn
    @property
    def price(self):
        return self.__price

    # Instance method: Cập nhật trạng thái kinh doanh
    def toggle_available(self):
        # Đảo ngược trạng thái: True thành False, False thành True
        self.is_available = not self.is_available


# --- DỮ LIỆU KHỞI TẠO MẪU ---
menu = [
    Drink("CF01", "Cà phê sữa", 35000),
    Drink("TS01", "Trà sữa matcha", 45000),
    Drink("TD01", "Trà đào cam sả", 40000)
]


# --- CHƯƠNG TRÌNH ĐIỀU KHIỂN (TERMINAL) ---
def main():
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE ===")
        print("1. Xem danh sách đồ uống")
        print("2. Thêm đồ uống mới")
        print("3. Cập nhật trạng thái kinh doanh")
        print("4. Thoát chương trình")
        print("==============================================")
        
        choice = input("Chọn chức năng (1-4): ")

        # CHỨC NĂNG 1: XEM DANH SÁCH
        if choice == '1':
            print("\n--- DANH SÁCH ĐỒ UỐNG ---")
            print(f"{'Mã món':<6} | {'Tên món':<16} | {'Giá bán':<7} | {'Trạng thái'}")
            print("-" * 50)
            
            for drink in menu:
                # Chuyển đổi boolean thành chuỗi hiển thị
                status = "Đang bán" if drink.is_available else "Ngừng bán"
                # Lưu ý: gọi drink.price (thông qua property), không gọi drink.__price
                print(f"{drink.code:<6} | {drink.name:<16} | {drink.price:<7} | {status}")

        # CHỨC NĂNG 2: THÊM ĐỒ UỐNG
        elif choice == '2':
            code = input("\nNhập mã món: ").strip()
            
            # Kiểm tra mã món trùng lặp (Dùng hàm any() để duyệt nhanh danh sách)
            if any(drink.code == code for drink in menu):
                print("Mã món đã tồn tại trong hệ thống!")
                continue
                
            name = input("Nhập tên món: ").strip()
            
            try:
                price = int(input("Nhập giá bán: "))
                if price <= 0:
                    print("Giá bán không hợp lệ!")
                    continue
            except ValueError:
                # Xử lý trường hợp người dùng nhập chữ thay vì số
                print("Giá bán không hợp lệ!")
                continue
                
            # Tạo Object mới và thêm vào danh sách
            new_drink = Drink(code, name, price)
            menu.append(new_drink)
            print(f"Thành công: Đã thêm món {name} vào thực đơn!")

        # CHỨC NĂNG 3: CẬP NHẬT TRẠNG THÁI
        elif choice == '3':
            code_to_update = input("\nNhập mã món cần cập nhật: ").strip()
            
            # Tìm kiếm món trong list
            found = False
            for drink in menu:
                if drink.code == code_to_update:
                    drink.toggle_available() # Gọi phương thức cập nhật
                    new_status = "Đang bán" if drink.is_available else "Ngừng bán"
                    
                    print(f"\nĐã cập nhật trạng thái món {drink.code}.")
                    print(f"Trạng thái hiện tại: {new_status}")
                    found = True
                    break
            
            if not found:
                print("Không tìm thấy món có mã này!")

        # CHỨC NĂNG 4: THOÁT
        elif choice == '4':
            print("\nCảm ơn bạn đã sử dụng hệ thống quản lý thực đơn Rikkei Coffee!")
            break
            
        else:
            print("\nLựa chọn không hợp lệ, vui lòng chọn lại!")


# Chạy chương trình
if __name__ == "__main__":
    main()# --- THIẾT KẾ CLASS DRINK ---
class Drink:
    def __init__(self, code, name, price):
        self.code = code
        self.name = name
        # Đóng gói giá bán (không cho phép sửa trực tiếp)
        self.__price = price
        # Trạng thái kinh doanh mặc định là True (Đang bán)
        self.is_available = True

    # Sử dụng @property để lấy giá bán an toàn
    @property
    def price(self):
        return self.__price

    # Instance method: Cập nhật trạng thái kinh doanh
    def toggle_available(self):
        # Đảo ngược trạng thái: True thành False, False thành True
        self.is_available = not self.is_available


# --- DỮ LIỆU KHỞI TẠO MẪU ---
menu = [
    Drink("CF01", "Cà phê sữa", 35000),
    Drink("TS01", "Trà sữa matcha", 45000),
    Drink("TD01", "Trà đào cam sả", 40000)
]


# --- CHƯƠNG TRÌNH ĐIỀU KHIỂN (TERMINAL) ---
def main():
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE ===")
        print("1. Xem danh sách đồ uống")
        print("2. Thêm đồ uống mới")
        print("3. Cập nhật trạng thái kinh doanh")
        print("4. Thoát chương trình")
        print("==============================================")
        
        choice = input("Chọn chức năng (1-4): ")

        # CHỨC NĂNG 1: XEM DANH SÁCH
        if choice == '1':
            print("\n--- DANH SÁCH ĐỒ UỐNG ---")
            print(f"{'Mã món':<6} | {'Tên món':<16} | {'Giá bán':<7} | {'Trạng thái'}")
            print("-" * 50)
            
            for drink in menu:
                # Chuyển đổi boolean thành chuỗi hiển thị
                status = "Đang bán" if drink.is_available else "Ngừng bán"
                # Lưu ý: gọi drink.price (thông qua property), không gọi drink.__price
                print(f"{drink.code:<6} | {drink.name:<16} | {drink.price:<7} | {status}")

        # CHỨC NĂNG 2: THÊM ĐỒ UỐNG
        elif choice == '2':
            code = input("\nNhập mã món: ").strip()
            
            # Kiểm tra mã món trùng lặp (Dùng hàm any() để duyệt nhanh danh sách)
            if any(drink.code == code for drink in menu):
                print("Mã món đã tồn tại trong hệ thống!")
                continue
                
            name = input("Nhập tên món: ").strip()
            
            try:
                price = int(input("Nhập giá bán: "))
                if price <= 0:
                    print("Giá bán không hợp lệ!")
                    continue
            except ValueError:
                # Xử lý trường hợp người dùng nhập chữ thay vì số
                print("Giá bán không hợp lệ!")
                continue
                
            # Tạo Object mới và thêm vào danh sách
            new_drink = Drink(code, name, price)
            menu.append(new_drink)
            print(f"Thành công: Đã thêm món {name} vào thực đơn!")

        # CHỨC NĂNG 3: CẬP NHẬT TRẠNG THÁI
        elif choice == '3':
            code_to_update = input("\nNhập mã món cần cập nhật: ").strip()
            
            # Tìm kiếm món trong list
            found = False
            for drink in menu:
                if drink.code == code_to_update:
                    drink.toggle_available() # Gọi phương thức cập nhật
                    new_status = "Đang bán" if drink.is_available else "Ngừng bán"
                    
                    print(f"\nĐã cập nhật trạng thái món {drink.code}.")
                    print(f"Trạng thái hiện tại: {new_status}")
                    found = True
                    break
            
            if not found:
                print("Không tìm thấy món có mã này!")

        # CHỨC NĂNG 4: THOÁT
        elif choice == '4':
            print("\nCảm ơn bạn đã sử dụng hệ thống quản lý thực đơn Rikkei Coffee!")
            break
            
        else:
            print("\nLựa chọn không hợp lệ, vui lòng chọn lại!")


# Chạy chương trình
if __name__ == "__main__":
    main()