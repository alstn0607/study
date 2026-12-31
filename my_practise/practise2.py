# 2. 가정용, 상업용, 공업용 수도계량기

print("----Menu--------")
print("1. 가정용 (liter당 50원)")
print("2. 상업용 (liter당 45원)")
print("3. 공업용 (liter당 30원)")
print("-"*15)
num1 = input("메뉴를 선택하세요 => ").strip()
if  not num1.isdigit() :
    print("잘못된 입력입니다.")
    exit()

print("-"*15)

num2 = input("사용량을 입력하세요 => ").strip()
if  not num2.isdigit() :
    print("잘못된 입력입니다.")
    exit()

print("-"*15)

num1_i = int(num1)
num2_i = int(num2)

if num1_i == 1 :
    result = num2_i * 50
elif num1_i == 2 :
    result = num2_i * 45
elif num1_i == 3 :
    result = num2_i * 30
else :
    print("잘못된 입력입니다.")
    exit()

result_f = float(result)
result_f = result + (result * 0.05)


print("="*15)
print(f"사용자 코드 : {num1_i}")
print(f"사용자 요금 : {result}")
print(f"총수도 요금 : {result_f}")
print("="*15)