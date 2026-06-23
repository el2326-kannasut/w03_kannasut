# String Methods
call_sign = "   bravo   "
massage = "EMERGENCY RADIO"

#การจัดการ white Space
clean_call_sign = call_sign.strip()
print(clean_call_sign)

#การเปลี่ยนเป็นตัวพิมพ์ใหญ่
upper_call_sign = clean_call_sign.upper()
lower_massage = massage.lower()
print(upper_call_sign)
print(lower_massage)


# ตรวจสอบข้อความ
if "emergency" in lower_massage:
    print("ข้อความอยู่")