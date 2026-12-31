# 3. 1부터 1000까지의 홀수의 합, 짝수의 합, 총합을 출력하세요.
# <출력형태>
# 1 부터 1000까지의 총합 __
# 1 부터 1000까지의 홀수의 합 __
# 1 부터 1000까지의 짝수의 합 __

result = 0
hresult = 0
jresult = 0

for i in range(1,1001):
    result = result + i

for e in range(1,1001,2):
    hresult = hresult + e    

for d in range(2,1001,2):
    jresult = jresult + d    

print(f"1 부터 1000까지의 총합 : {result}")
print(f"1 부터 1000까지의 홀수의 합 : {hresult}")
print(f"1 부터 1000까지의 짝수의 합 : {jresult}")