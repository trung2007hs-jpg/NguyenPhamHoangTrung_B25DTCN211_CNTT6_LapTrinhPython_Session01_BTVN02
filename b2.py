# 1. Phân tích lỗi
# - Hiện tượng: Cân nặng hiển thị đúng số nhưng kiểm tra kiểu dữ liệu lại ra `<class 'str'>`.
# - Nguyên nhân: Hàm `input()` trong Python mặc định luôn trả về kiểu chuỗi (`str`). 
# Người viết code trước không ép kiểu cho biến `weight`, 
# dẫn đến việc hệ thống không thể tính toán chỉ số BMI ở các bước sau.

# 2. Cách khắc phục
# - Bổ sung hàm số thực `float()` bọc ngoài hàm `input()` ở phần nhập cân nặng 
# để chuyển đổi dữ liệu từ chuỗi sang số thực trước khi lưu trữ.

print("--- HỆ THỐNG NHẬP CHỈ SỐ SINH TỒN ---")
name_patient = input("Nhập tên bệnh nhân : ")
weight = float(input("Nhập cân nặng bệnh nhân : "))
print("--- KIỂM TRA DỮ LIỆU LƯU TRỮ ---")
print("Bệnh nhân : ", name_patient)
print("Cân nặng đã nhập : ", weight)