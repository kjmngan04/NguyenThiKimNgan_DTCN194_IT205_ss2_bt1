print('-- EMERGENCY TRIAGE SYSTEM --')
heart_rate = int(input("Enter patient's heart rate (bpm): " ))
# Hệ thống phân loại ưu tiên
if heart_rate > 100:
    print("Priority: YELLOW - Abnormal. Monitor closely.")
elif heart_rate > 120:
    print("Priority: RED - Critical condition! Immediate action required.")
elif heart_rate < 60:
    print("Priority: BLUE - Bradycardia. Require ultrasound.")
else:
    print("Priority: GREEN - Stable. Please wait in the lobby.")

print("Triage process completed.")

#Chỉ ra nguyên nhân tại sao khối lệnh RED bị bỏ qua.
#vì elif xét lần lượt, nó sẽ dừng luôn khi có dk đúng, cụ thể ở bài này heart_rate > 100 đúng nên dừng chạy

#sửa code

print('-- EMERGENCY TRIAGE SYSTEM --')
heart_rate = int(input("Enter patient's heart rate (bpm): " ))
# Hệ thống phân loại ưu tiên
if heart_rate > 120:
    print("Priority: RED - Abnormal. Monitor closely.")
elif heart_rate > 100:
    print("Priority: YELLOW - Critical condition! Immediate action required.")
elif heart_rate < 60:
    print("Priority: BLUE - Bradycardia. Require ultrasound.")
else:
    print("Priority: GREEN - Stable. Please wait in the lobby.")

print("Triage process completed.")