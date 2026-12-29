# for_test1.py
print("파이썬")
print("파이썬")
print("파이썬")
print("파이썬")
print("파이썬")
print("="*40)
for i in range(5): #0부터 4까지의 범위
    print("파이썬:",i+1)

for i in range(1,5): #1부터 4까지의 범위
    print("Django:",i)

print("="*10)
# for문으로 *을 10개 출력하기 - **********
for row in range(10):
    for i in range(10):
        print(("*"),end=" ")
    print() #마지막에 줄바꿈 실행