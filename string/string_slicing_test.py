# string_slicing_test.py
# 문자열의 인덱싱과 슬라이싱 기능
str1 = "python programming"
print(str1)
# 문자열은 내부적으로 index를 갖고 있다.
print(str1[0])
print(str1[1])
print("문자열의 길이:",len(str1))

# 마지막문자열
print(f"마지막 문자:{str1[len(str1)-1]}")
print(f"마지막 문자:{str1[18-1]}")
print("마지막 문자:",str1[len(str1)-1])
print(str1[-1])
print(str1[-2])
# 문자열 슬라이싱
print(str1[0:5]) # start ~ end-1 index
print(str1[:8])
print(str1[8:])
print(str1[:])