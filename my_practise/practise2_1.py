# 2. 가정용, 상업용, 공업용 수도계량기 [리스트로 정리]

menu = ["가정용","상업용","공업용"]
price = [50, 45, 30]

print("----Menu--------")
for i in range(len(menu)):
    print(f" {menu[i]}, (liter당 {price[i]}원)")
print("-"*15)
num1 = input("메뉴를 선택하세요 => ")

select = ["1", "2", "3"]
if num1 not in select:
    print("잘못된 입력입니다.")
    exit()
print("-"*15)
print(num1)
num2 = input("사용량을 입력하세요 => ")
if not num2.isdigit():
    print("잘못된 입력입니다.")
    exit
print("-"*15)
print(num2)
print("-"*15)
num1 = int(num1)
num2 = int(num2)

result = num2 * price[num1-1]

print("="*15)
print(f"사용자 코드 : {num1}")
print(f"사용요금 : {num2}")
print(f"총수도요금 : {result}")