patient_name = (input('Nhập tên bệnh nhân: '))
year = int(input('Nhập năm sinh: '))
day_sick = int(input('Nhập số ngày bị bệnh: '))
temps = int(input('Nhập nhiệt độ cơ thể(*C): '))
medical_fee = float(input('Nhập chi phí khám: '))

# validate
if patient_name == '' or (year < 1900 and year > 2026) or (temps < 30 and temps > 45) or day_sick <= 0 or medical_fee <=0:
    print('Nhập sai dữ liệu')
# tính toán
age = 2026 - year
# so sánh
if temps > 38 and day_sick > 3:
    print('Nguy hiểm')
elif temps > 38:
    print('Sốt cao')
elif temps > 37.5:
    print('Sốt nhẹ')
else:
    print('Bình thường')

print('----Két quả----')
print('Tên: ',patient_name)
print('Tuổi: ',age)
print('Nhiệt độ: ',temps)
print('Số ngày bệnh: ',day_sick)
print('Phụ phí: ',medical_fee * 0.1)
print('Chi phí: ',medical_fee + medical_fee * 0.1)