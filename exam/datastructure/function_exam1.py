'''
문제1) 정수를 하나 받아가서 짝수면 True를 아니면 False를 반환하는 함수만들기
문제2) 정수를 받아가서 그 값이 음수거나 0이면 return None을 하고 양수이면 그 값까지의 합을 구하여
        반환하는 함수를 작성하시오
문제3) 점수를 받아가서 동급을 구하는 함수 90이상 A, 80이상 B, 70이상 C
        60이상 D, 나머지 F를 반환하는 함수를 작성하시오
'''

# 1번
def tf():
    num = int(input())
    if num % 2 == 0 :
        print("True")
    else :
        print("False")

tf()

# 강사님
def isEven(n):
    if n%2==0:
        return True
    return False

print( isEven(4))

# if없이
def isEven1(n):
    return n%2==0

print( isEven1(2))

# 2번 
def sum1(*value):
    result = sum(value)
    if result <= 0:
        return None
    return result

print(  sum1(-5,10))

# 강사님

def sigma(limit):
    if limit <= 0:
        return None
    
    s=0
    for i in range(0,limit+1):
        s = s + i
    return s

print(sigma(10))

# 산씨
def is_positive(number):
    if number > 0:
        total = 0
        for sum in range(1, number + 1):
            total = total + sum
        return total

print(is_positive(0))


# 3번

def jumsu(n):
    if n>=90:
        return "A"
    elif n>=80:
        return "B"
    elif n>=70:
        return "C"
    elif n>=60:
        return "D"
    return "F"

print(jumsu(40))

# 강사님

def getGrade(score):
    if score>=90:
            return "A"
    elif score>=80:
            return "B"
    elif score>=70:
            return "C"
    elif score>=60:
            return "D"
    return "F"

print(getGrade(20)) #카멜표기법 => getGrade, 스네이크표기법 => get_grade
