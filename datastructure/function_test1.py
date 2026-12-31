# 함수

# 함수의 정의
def print_3_times():
    print("Hello")
    print("Hello")
    print("Hello")

# 함수의 호출
print_3_times()

def line_print():
    print("-" * 50)

line_print()

# 원칙 : 함수 외부의 값을 내부로 전달하기 위한 목적으로 사용한다.
def line_print2(count):
    print("-" * count)

line_print2(5)
line_print2(10)
line_print2(15)
line_print2(20)
line_print2(25)

print("*"*50)

def line_print3(linecount, count):
    for i in range(0, linecount):
        print("-" * count)

line_print3(3, 5)
line_print3(5, 2)
line_print3(4, 20)

print("*"*50)

def line_print4(linecount, count, mark):
    for i in range(0, linecount):
        print(mark * count)

line_print4(3, 5, '-')
line_print4(5, 2, '$')
line_print4(4, 20, '!')

a = [1,2,3,4,5]
a[2]=10
print(a)


a = (1,2,3,4,5)
print(type(a), a)
# a[2] = 10 #error발생

a, b = 9, 8
print(a, b)
b, a = a, b
print(a, b)

c = 9, 8, 7
print(type(c), c)

#매개변수는 함수외부로부터 내부로 값을 전달하기 위한 목적의 변수이다
#그러면 함수의 내부로부터 외부로 값을 보내려면 return구문을 사용한다.
#return은 값을 보내기도하고 함수를 종료하고, 

def myadd(*values):
    sum = 0
    print(type(values))
    for i in values:
        print(i)
        sum = sum + i

    return sum #값도 반환, 메모리 정리까지 그리고 함수 끝내는데 필요한 동작을 한다.

a = myadd( 1,2 )
print("result:", a)

print("result:", myadd( 1,2,3 ))
print("result:", myadd( 1,2,3,4 ))
print("result:", myadd( 1,2,3,4,5 ))