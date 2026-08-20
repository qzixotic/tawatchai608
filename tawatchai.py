print("===== โปรแกรมคำนวณพื้นที่ =====")
print("1. สี่เหลี่ยม")
print("2. สามเหลี่ยม")
print("3. วงกลม")

choice = int(input("เลือกรูปทรงที่ต้องการคำนวณ: "))

if choice == 1:
    width = float(input("กรอกความกว้าง: "))
    length = float(input("กรอกความยาว: "))
    area = width * length
    print("พื้นที่สี่เหลี่ยม =", area, "ตารางหน่วย")

elif choice == 2:
    base = float(input("กรอกความยาวฐาน: "))
    height = float(input("กรอกความสูง: "))
    area = 0.5 * base * height
    print("พื้นที่สามเหลี่ยม =", area, "ตารางหน่วย")

elif choice == 3:
    radius = float(input("กรอกรัศมี: "))
    area = 3.14 * radius ** 2
    print("พื้นที่วงกลม =", area, "ตารางหน่วย")

else:
    print("เลือกเมนูไม่ถูกต้อง")