# list_func_test.py
# 리스트, 튜플, 집합 ... 등 여러 데이터가 저장된 자료구조에서 쓸 수 있는 함수
# 집계,통계 관련 함수
num_list = [10, 20, 30, 40, 50]
print("리스트의 길이:",len(num_list))
print("리스트의 합:",sum(num_list))
print("리스트의 저장된 요소의 최대값:",max(num_list))
print("리스트의 저장된 요소의 최소값:",min(num_list))

# in, not in
print(10 in num_list) # in은 지정한 값이 리스트에 포함되어 있으면 True
print(100 in num_list)
print("-"*50)
print(10 not in num_list)
print(10 not in num_list)