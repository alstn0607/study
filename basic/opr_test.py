# 연산자
num1 = 100
num2 = 3

# 산술연산자
# + , - , * , / , % , //
print("num ** num2 = ", (num1 ** num2))

# 비교연산자
print("num1 > num2 = ", (num1 > num2)) # 크다
print("num1 >= num2 = ", (num1 >= num2)) # 크거나 같다
print("num1 < num2 = ", (num1 < num2)) # 작다
print("num1 <= num2 = ", (num1 <= num2)) # 작거나 같다
print("num1 == num2 = ", (num1 == num2)) # 같다
print("num1 != num2 = ", (num1 != num2)) # 다르다

# 논리연산자 - and연산
num3 = 100
num4 = 10
print(num1>=90 and num4==10)
print(num1<90 and num4==10)
# or연산, ||(|)
print(num1>=90 or num4==10)
print(num1<90 or num4==10)
print(num1<90 or num4!=10)

if num1>=90 and num4==10 and num1 == "파이썬" :
    print("통과")
else :
    print("다시시작")
