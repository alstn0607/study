# 1. 미니계산기

num1 = input("값: ")
if  not num1.isdigit() :
    print("잘못된 입력입니다.")
    exit()
    

oper = input("연산자: ")
op = ["+","-","*","/"]
if oper not in op :
    print("잘못된 입력입니다.")
    exit()

num2 = input("값: ")
if not num2.isdigit() :
    print("잘못된 입력입니다.")
    exit()

num1_i = int(num1)
num2_i = int(num2)

if num2_i == 0 and oper == "/" :
            print("0으로 나눌수 없습니다.")
            exit()

if oper == "+" :
    result = num1_i + num2_i
elif oper == "-" :
    result = num1_i - num2_i
elif oper == "*" :
    result = num1_i * num2_i
elif oper == "/" :
    result = num1_i / num2_i

print(f"결과 :",result)