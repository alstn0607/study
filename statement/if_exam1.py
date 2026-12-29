# 숫자를 입력 받아 짝수와 홀수를 출력할 수 있도록 작업하기
num1 = int(input("숫자 : "))
name = input("성명입력 : ")
# 입력값: 성명 - 숫자
print("입력값: ", name, "-", num1)
print("입력값: %s - %d" % (name, num1)) #포맷스트링
print("입력값: {} - {}".format(name, num1)) #format메소드
print(f"입력값: {name} - {num1}") #f-string
if num1 % 2==0:
    print("짝수")
else:
    print("홀수")

print("=====================================")
if num1 % 2==0:
    print("짝수")
    if num1 > 90:
        print("90보다크다")
    else:
        print("90보다작다")
else:
    print("홀수")