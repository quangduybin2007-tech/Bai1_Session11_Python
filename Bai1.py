# Thông tin sản phẩm ban đầu
product_info = ("SP001", "Áo polo nam", "Size L", 299000)

# Lấy mã sản phẩm (Vị trí đầu tiên sử dụng index 0)
product_code = product_info[0]

# Lấy tên sản phẩm (Vị trí thứ hai sử dụng index 1)
product_name = product_info[1]

# Đếm số lượng thông tin sản phẩm bằng hàm len()
product_length = len(product_info)

# Cập nhật giá bán bằng cách khởi tạo một tuple mới hoàn toàn
# Cách 1: Sử dụng kỹ thuật cắt chuỗi (Slicing) kết hợp cộng tuple mới
product_info = product_info[:3] + (279000,)

# Cách 2 (Tường minh hơn): Tạo tuple mới dựa trên các biến đã trích xuất
# product_info = (product_code, product_name, product_info[2], 279000)

# Hiển thị thông tin kết quả trên màn hình Console theo đúng yêu cầu
print("Mã sản phẩm:", product_code)
print("Tên sản phẩm:", product_name)
print("Số lượng thông tin sản phẩm:", product_length)
print("Thông tin sản phẩm sau cập nhật:", product_info)