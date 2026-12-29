#모듈 사용해보기
#표준모듈의 종류확인 - 파이썬 설치하면 자동으로 포함되는 모듈
#  -> help는 내장함수 
#           ________
#       파이썬 설치하면 자동으로 사용할 수 있도록 제공되는 기본함수

# help("modules")
'''
여러 줄 주석문 사용
[모듈]
- random은 파이썬에서 모듈이라고 부른다.
- 외부 모듈의 기능을 쓰기위해서 import해서 사용
- 모듈은 .py파일로 묶어놓은 코드 묶음
- import를 하면 모듈명이 변수처럼 사용할 수 있도록 내부에 등록
'''
import random

num1 = random.randrange(1, 7) # start ~ end-1 : 1 ~ 6사이 값이 랜덤하게 발생
print(num1)
print(random.randrange(1, 11, 2))
print(random.randint(1,6)) # start와 end를 모두 포함