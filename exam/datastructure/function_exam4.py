# 함수 사각형면적, 원의면적 , 삼각형의 면적을 구하는 함수를 만들고
'''
1. 사각형(가로x세로)
2. 원(3.14*r*r)
3. 삼각형(밑변*높이/2)
선택 : 1
가로 : 6
세로 : 7
면적은 42입니다.
'''
def prints():
    print("1. 사각형")
    print("2. 원")
    print("3. 삼각형")
    print("4. 종료")
    num1 = input("선택 : ")
    sel = ["1","2","3","4"]
    if num1 not in sel:
        print("다시 선택하세요.")
        return prints()
    
    if num1 == "1":
        num2 = int(input("가로 : "))
        num3 = int(input("세로 : "))
        result = num2 * num3
        print(f"면적은 {result} 입니다.")
    elif num1 == "2":
        r = int(input("반지름 : "))
        result = 3.14 * r * r
        print(f"면적은 {result} 입니다.")
    elif num1 == "3":
        ba = int(input("밑변 : "))
        he = int(input("높이 : "))
        result = ba * he / 2
        print(f"면적은 {result} 입니다.")
    elif num1 == "4":
        exit()
    return prints()

prints()

# 산씨 코드
sel_shape = int(input("면적을 구하고 싶은 도형을 선택하세요. 1.사각형 2.원 3.삼각형 : "))

def square(width, height):
    square_total = width * height
    return square_total

def circle(diameter):
    radius = diameter / 2
    circle_total = radius * radius * 3.14
    return circle_total

def triangle(width, height):
    triangle_total = width * height / 2
    return triangle_total

if sel_shape == 1:
    width = int(input("가로를 입력하세요 : "))
    height = int(input("세로를 입력하세요 : "))
    print(square(width, height))
elif sel_shape == 2:
    diameter = int(input("지름을 입력하세요 : "))
    print(circle(diameter))
elif sel_shape == 3:
    width = int(input("밑변의 길이를 입력하세요 : "))
    height = int(input("높이를 입력하세요 : "))
    print(triangle(width, height))
else:
    print("잘못 입력하셨어요. 다시 시도해주세요.")

# 지피티 간략화 코드
def prints():
    print("1. 사각형\n2. 원\n3. 삼각형\n4. 종료")
    num1 = input("선택 : ")

    if num1 == "1":
        result = int(input("가로 : ")) * int(input("세로 : "))

    elif num1 == "2":
        result = 3.14 * int(input("반지름 : ")) ** 2

    elif num1 == "3":
        result = int(input("밑변 : ")) * int(input("높이 : ")) / 2

    elif num1 == "4":
        return

    else:
        print("다시 선택하세요.")
        return prints()

    print(f"면적은 {result} 입니다.")
    return prints()

prints()

# 강사님
def rectangle():
    width = int(input("가로 : "))
    height = int(input("세로 : "))
    surface = width * height
    print(f"가로:{width} 세로:{height} 사강형의 면적은 {surface} 입니다.")

def triangle():
    width = int(input("밑변: "))
    height = int(input("높이: "))
    sulface = int(input("면적: "))
    print(f"가로:{width} 세로:{height} 삼각형의 면적은 {sulface}입니다.")

def circle():
    r = int(input("반지름 : "))
    sulface = r * r * 3.14
    print(f"반지름 : {r} 인 원의 면적은 {sulface} 입니다.")

def main():
    while True: #무한반복
        print("1.사각형")
        print("2.원")
        print("3.삼각형")
        print("4.종료")
        sel = input("선택: ")
        if sel == "1":
            rectangle()
        elif sel == "2":
            circle()
        elif sel == "3":
            triangle()
        else:
            break #while 종료 -> 함수 종료
    