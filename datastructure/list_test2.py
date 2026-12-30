# 빈 리스트 만들기
# list()함수와 []리스트리터럴 기호로 생성할 수 있다.
my_list1 = []
my_list2 = list()
print(my_list1)
print(my_list2)

print(len(my_list1))
print(len(my_list2))

# range를 리스트로 생성
# range(start,stop,step)
# start = 0, stop = 100(100은 포함되지 않는다.), step = 1
# 0 부터 99 까지 1씩 증가하는 시퀀스한 값을 갖고 있는 객체
my_list3 = list(range(100))
print(range(100))
print(my_list3)
print(len(my_list3))
print("-"*50)
# 문자열을 리스트로 변환하기
my_list4 = list("python")
print(my_list4)
print(len(my_list4))

# 리스트의 index
# 앞에서 액세스 : 0, 1, 2, ....
# 뒤에서 액세스 : -1, -2, ....
print("-"*50)
print(my_list4[5])
print(my_list4[-1])
print(my_list4[-6])