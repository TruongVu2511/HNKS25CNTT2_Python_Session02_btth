from datetime import datetime 

name = input('Nhập tên bệnh nhận : ')
birth_year = int(input('Nhập năm sinh : '))
day_disease = int(input('Nhập số ngày bị bệnh : '))
temperature = float(input('Nhập nhiệt độ cơ thể : '))
expense = float(input('Nhập chi phí khám : '))

if name == "" :
    print('Lỗi : Tên không được để trống')
if birth_year < 1900 and birth_year > datetime.now().year :
    print('Lỗi : Năm sinh phải nằm trong khoảng 1900 đến năm hiện tại')
if day_disease < 0 :
    print('Lỗi : Số ngày bị bệnh phải >= 0')
if temperature < 30 and temperature > 45 :
    print('Lỗi : Nhiệt độ phải nằm trong khoảng 30 đến 45')
if expense < 0 :
    print('Lỗi : Chi phí khám phải > 0')
    
age = datetime.now().year - birth_year
surcharge = 0.1*expense
total_expense = expense + surcharge

if temperature > 38 and day_disease > 3 :
   status = 'Nguy hiểm'
elif temperature > 38 :
    status = 'Sốt cao'
elif temperature > 37.5 :
    status = 'Sốt nhẹ'
else :
    status = 'Bình thường'
    
if temperature > 38 and day_disease > 3 :
    if age > 60 :
        prioritize = 'Cấp cứu'
    else :
        prioritize = 'Ưu tiên cao'
else :
    prioritize = 'Bình thường'
    
if total_expense > 500000 :
    level_ex = 'Cao'
else :
    level_ex = 'Thấp'
    
    
print("\n--- KẾT QUẢ ---\n")
print(f"Tên : {name}")
print(f"Tuổi : {age}")
print(f"Nhiệt độ : {temperature}°C")
print(f"Số ngày bệnh : {day_disease}\n")

print(f"Tình trạng : {status}")
print(f"Mức độ ưu tiên : {prioritize}\n")
print(f"Tổng chi phí : {total_expense}")
print(f"Mức chi phí : {level_ex}")


