score = float(input("Nhập điểm trung bình của học sinh: "))
menu_choice = input("Chọn menu món nước: ")
grade = ""
drink_name = ""

#  Xếp loại học lực theo điểm trung bình
if score > 8:
    grade = "Giỏi"
elif score >= 6:
    grade = "Khá"
else:
    grade = "Yếu"

# Hiển thị món nước tương ứng với lựa chọn của người dùng
if menu_choice == "1":
    drink_name = "Trà chanh"
elif menu_choice == "2":
    drink_name = "Trà sữa"
else:
    drink_name = "Bạn đã chọn sai menu"

print("--- THÔNG TIN SINH VIÊN ---")
print(f"Điểm trung bình: {score}")
print(f"Xếp loại học lực: {grade}")
print(f"Lựa chọn menu: {menu_choice}")
print(f"Món nước: {drink_name}")


