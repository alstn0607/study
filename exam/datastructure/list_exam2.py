# list_exam2.py
'''
    1. python programming 문자열을 거꾸로 출력될 수 있도록 작성
       gnimmargorp nohtyp로 출력될 수 있도록
       => 문자열액세스

       2. python programming문자열을 리스트로 변환하고 - list_test2.py에서 문자열로 리스트생성
                                                                        list()활용해서 해보기
        1) python programming 출력하기 - list_test1.py에서 리스트를 for문으로 액세스
        2) gnimmargorp nohtyp 출력하기
            =>1)번과 2)번을 각각의 for문으로 처리하기
'''

# str1 = "python programming"

# for i in range(len(str1)-1, -1, -1):
#     print(str1[i], end="")
# print("-"*50)

str1 = list("python programming")

for i in range(0,len(str1)):
    print(str1[i],end="")
print()

print("-"*50)

for r in range(len(str1)-1, -1, -1):
    print(str1[r],end="")
print()

