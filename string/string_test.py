# string_test.py
# 문자열 작성하기
str1 = "python"
str2 = 'python'
str3 = '''
        python
        programming
     '''
str4 = """
        python
        programming
    """

# 타입 확인
print(str1, type(str1))
print(str2, type(str2))
print(str3, type(str3))
print(str4, type(str4))

# 문자열 +, * 연산자 활용
str5 = "python programming"
str6 = "재밌다"
# 100이 숫자이므로 문자열로 변환 후 작업
print(str5 + str6 + str(100))
print(str5 * 3) # 반복 출력할 횟수

# 문자열을 구성하는 문자들은 내부에 숫자로 변환이 가능하다. - ASCII
str7 = "a"
str8 = "A"
print(str7)
print(str8)

# ord함수 : 문자 => ASCII로 변환
print(ord(str7))
print(ord(str8))
print(ord(str8)+3)
# chr함수 : ASCII => 문자로 변환
print(chr(ord(str7)))
print(chr(ord(str8)))
print(chr(ord(str8)+3))

# 문자열 내부에 특수문자를 처리하는 경우
print("방탄소년단의 멋진 '제이홉'")
print('방탄소년단의 멋진 "제이홉"')
print("방탄소년단의 멋진 \"제이홉\"")