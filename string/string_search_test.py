# string_search_test.py
# 문자열 검색 관련함수 - count, index, find
str1 = "Python yP"
result = str1.count("P")
print(result, "개의 문자가 반복 출력")

# 문자열내부에서 찾는 문자가 존재하는 경우 index반환
print(str1.find("y"), "번 위치")
print(str1.rfind("y"), "번 위치")
print(str1.index("y"), "번 위치")

# 찾는 문자열이 없는 경우
print(str1.find("j"), "번 위치") #-1리턴
# print(str1.index("j"), "번 위치") # index를 사용하는 경우 찾는 문자열이 없으면 error발생

# 해당 문자열로 시작하거나 종료하는 경우 True/False를 리턴
print(str1.startswith("Py"))
print(str1.endswith("py"))