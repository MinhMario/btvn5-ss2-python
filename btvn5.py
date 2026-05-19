ho_ten = input("Nhập họ và tên bệnh nhân: ")
age = int(input("Nhập tuổi: "))
spo2 = float(input("Nhập nồng độ oxy trong máu - SpO2 (%): "))
nhip_tim = int(input("Nhập nhịp tim (nhịp/phút): "))

bao_hiem = input("Có thẻ Bảo hiểm Y tế không? (yes/no): ")
while bao_hiem != "yes" and bao_hiem != "no":
    print("Vui lòng chỉ nhập 'yes' oặch 'no'.")
    bao_hiem = input("Có thẻ Bảo hiểm Y tế không? (yes/no): ")
if(spo2<90 or nhip_tim>120):
    state='Bao dong do'
elif(spo2>=90 and spo2<=95 or (nhip_tim>=100 and nhip_tim<=120)):
    state='Bao dong vang'
else:
    state='Xanh'
basic=5000000
if(age<6 or age>=80):
    fee=0   
elif bao_hiem=='yes' :
    fee=basic*0.5
else:
    fee=basic