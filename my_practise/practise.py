# 1. 미니계산기

num1 = input("값: ")
if  not num1.isdigit() :
    print("잘못된 입력입니다.")
    if not num1.isdigit() :
        exit()
    

oper = input("연산자: ")
op = ["+","-","*","/"]
if oper not in op :
    print("잘못된 입력입니다.")
    if oper not in op:
        exit()

num2 = input("값: ")
if not num2.isdigit() :
    print("잘못된 입력입니다.")
    if not num2.isdigit() :
        exit()

if oper == "+" :
    print("값: ", num1 + num2)
elif oper == "-" :
    print("값: ", num1 - num2)
elif oper == "*" :
    print("값: ", num1 * num2)
elif oper == "/" :
    if num2 == 0 :
            print("0으로 나눌수 없습니다.")
    print("값: ", num1 / num2)