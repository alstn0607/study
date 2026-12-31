'''
문제) 주급계산하기
이름, 근무시간, 시간당금액 주급 구하기 -1명분 (10분)
'''

name = []
time = []
hprice = []

for i in range(1):
     name.append(input("이름 : "))
     time.append(int(input("근무시간 : ")))
     hprice.append(int(input("시급 : ")))
                  
price = []

for p in range(len(time)):
     price.append(time[p] * hprice[p] * 7)

print(f"이름:{name}\n근무시간:{time}\n시급급:{hprice}원")
print(f"주급:{price}")

# 강사님

mydic = {} #dict타입 -
def pay_input():
     name = input("이름 : ")
     work_time = int(input("일한시간 : "))
     per_pay = int(input("시간당급여액"))
     mydic["이름"] = name
     mydic["근무시간"] = work_time
     mydic["시간당급여액"] = per_pay

def process():
     mydic["급여"] = mydic["근무시간"] * mydic["시간당급여액"]

def print_pay():
     print(f"{mydic["이름"]} 님의 급여는 {mydic["급여"]} 입니다.")


pay_input()
process()
print_pay()

