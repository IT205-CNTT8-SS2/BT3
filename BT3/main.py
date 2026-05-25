name = input("Nhập tên bệnh nhân: ")
age = int(input("Nhập tuổi bệnh nhân: "))



print("-----Thông tin bệnh nhân-----")
print("Tên Bệnh Nhân: ", name)
if age < 6 :
    print( "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi.")
elif  80 < age :
    print( "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa.")
else:
    print("KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh.")
