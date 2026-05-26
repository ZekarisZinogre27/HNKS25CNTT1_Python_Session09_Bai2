# 1. Code cũ 
"""
# Danh sách đơn hàng ban đầu
express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]

# Thêm đơn hàng mới vào cuối danh sách
express_orders.append("GE104")

# Chèn đơn hàng hỏa tốc vào đầu danh sách
express_orders.insert(0, "GE100-FAST")

# Sửa mã đơn hàng bị nhập sai
express_orders[1] = "GE102-UPDATED"

# Xóa đơn hàng bị khách hủy
express_orders.pop(3)

# Lấy đơn hàng đầu tiên ra để bắt đầu giao
current_order = express_orders.pop()

print("Danh sách đơn hàng còn lại:", express_orders)
print("Đơn hàng đang giao:", current_order)
"""

# 2. Phân tích
"""
Sau khi chạy dòng lệnh express_orders.insert(0, "GE100-FAST") express_orders sẽ thêm giá trị "GE100-FAST" vào index 0
Tất cả các phần tử cũ bị dịch lùi về phía sau (sang phải) 1 vị trí. Danh sách lúc này biến thành:
    ["GE100-FAST", "GE101", "GE102-WRONG", "GE103-CANCEL"]

Dòng express_orders[1] = "GE102-UPDATED" sửa nhầm đơn hàng "GE101" thay vì sửa "GE102-WRONG" vì lúc
nãy ta có thêm "GE100-FAST" vào đầu hàng nên phần tử đã thay đổi (lùi sau) nên lúc này index 1 đang là "GE101" còn 
"GE102-WRONG" thì đang nằm ở index 2

Sau khi chèn "GE100-FAST" vào đầu danh sách, "GE102-WRONG" đang nằm ở index 2 (giải thích ở câu trước)

Đề bài sai vì kết quả in ra hiện tại khi đang chạy code cũ đang là:
Danh sách đơn hàng còn lại: ['GE100-FAST', 'GE102-UPDATED', 'GE102-WRONG']
Đơn hàng đang giao: GE104
Nhưng để có thể đáp ứng đúng yêu cầu là xóa đúng thì ta có thể dùng .remove("Giá trị bạn cần xóa")
Vì .remove() sẽ tìm và xóa theo giá trị bên trong chứ không cần thông qua index như .pop()

.pop() không truyền index sẽ lấy và xóa phần tử tồn tại ở cuối danh sách

Dòng current_order = express_orders.pop() đang lấy sai đơn hàng đang giao vì theo đề bài ta phải lấy đơn
hàng đầu tiên để giao hàng nhưng vì không truyền index nên như đã giải thích ở trên thì .pop() không truyền index
sẽ lấy và xóa phần tử tồn tại ở cuối danh sách

Muốn lấy đơn hàng đầu tiên trong danh sách ra để giao, ta phải truyền index 0 vào:
    current_order = express_orders.pop(0)

Muốn chương trình cho ra kết quả đúng, cần sửa lại 3 dòng thao tác cốt lõi:
Dòng cập nhật mã sai: Sửa index từ 1 thành 2.
Dòng xóa đơn hủy: Nên dùng remove() thay vì pop(3) để an toàn và đúng nghiệp vụ, hoặc tính toán lại index chính xác.
Dòng lấy đơn hàng ra giao: Sửa pop() thành pop(0)
"""
# 3. Code mới (Cho code cũ vào trong """""" để chạy code mới)

# Danh sách đơn hàng ban đầu
express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]

# Thêm đơn hàng mới vào cuối danh sách
express_orders.append("GE104")

# Chèn đơn hàng hỏa tốc vào đầu danh sách
express_orders.insert(0, "GE100-FAST")

# Sửa mã đơn hàng bị nhập sai
express_orders[2] = "GE102-UPDATED"

# Xóa đơn hàng bị khách hủy
express_orders.remove("GE103-CANCEL")

# Lấy đơn hàng đầu tiên ra để bắt đầu giao
current_order = express_orders.pop(0)

print("Danh sách đơn hàng còn lại:", express_orders)
print("Đơn hàng đang giao:", current_order)