name_patient = input('Họ và tên bệnh nhân: ')
age = int(input('Tuổi của bệnh nhân: '))
if name_patient.strip() == "" or age < 0 or age > 150:
    print("LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")

else:
   
    if age < 6:
        result = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."
    elif age >= 80:
        result = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."
    else:
        result = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."
    print("\n===== PHIẾU KHÁM BỆNH ĐIỆN TỬ =====")
    print(f"Tên: {name_patient}")
    print(f"Tuổi: {age}")
    print(f"Kết quả phân luồng: {result}")
  
# Chương trình nhập tên và tuổi bệnh nhân.
# Sau đó hệ thống sẽ in phiếu khám bệnh hoặc báo lỗi nếu dữ liệu sai.
# Dùng if-elif-else để kiểm tra dữ liệu và phân loại bệnh nhân theo độ tuổi.
# Nhập tên và tuổi.
# Nếu dữ liệu sai thì báo lỗi.
# Nếu dữ liệu đúng thì phân loại bệnh nhân.
# Cuối cùng in phiếu khám bệnh.