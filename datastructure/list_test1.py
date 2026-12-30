# list_test1.py
print(range(100)) # 범위에 대한 정보를 갖고 있는 객체
jumsu_list = [100, 95, 50, 100, 98]
subject_list = ["python", "django", "fastAPI"]
# 파이썬은 같은 데이터 타입이 아니라도 하나의 리스트에 저장할 수 있다.
my_list = [120, "python"]
print(jumsu_list)
print(subject_list)
print(my_list)

# 리스트에 저장된 요소를 액세스
print(jumsu_list[0])
print(subject_list[1])
# print(jumsu_list[5]) 5번 index가 없기 때문에 IndexError발생

# 파이썬의 리스트 길이를 구하는 기능
# 리스트의 마지막 index => len의 결과 -1
print(len(subject_list))
print(len(subject_list)-1)
print(len(jumsu_list))

# 타입확인
print("타입 = ", type(jumsu_list))
print("타입 = ", type(subject_list))
print("타입 = ", type(my_list))

# 리스트에 저장된 모든 요소를 액세스
for i in jumsu_list:
    print(i)

for i in subject_list:
    print(i)