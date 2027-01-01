# for문 한번만 돌리기

result = 0
hresult = 0
jresult = 0

for i in range(1,1001):
    result = result + i
    if i % 2 == 0:
        jresult = jresult + i
    elif i % 2 != 0:
        hresult = hresult + i

print(f"1 부터 1000까지의 총합 : {result}")
print(f"1 부터 1000까지의 짝수의 합 : {jresult}")
print(f"1 부터 1000까지의 홀수의 합 : {hresult}")