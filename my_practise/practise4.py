'''
4. 1보다 크고 10보다 작은 정수를 입력받아서 아래와 같은 실행 결과가
나타나도록 작성하세요. 입력받은 숫자에 해당하는 구구단을 완성시키는
프로그램 입니다, 2보다 작거나 9보다 큰 정수가 입력될 경우에는
"잘못된 숫자가 입력되었습니다."라는 경고 메시지를 출력하고 프로그램을
종료합니다.
<출력예시>
3 * 1 = 3
3 * 2 = 6
.
.
3 * 9 = 27
'''
num_list = []
for i in range(2,10):
    num_list.append(i)

num1 = input("단: ")

if not num1.isdigit():
    print("숫자를 입력해 주세요")
elif int(num1) not in num_list:
    print("잘못된 숫자가 입력되었습니다.")
    exit()
else :
    num1 = int(num1)
    for e in range (1,10):
        num2 = num1 * e
        print("%d * %d = %d\t" % (num1, e, num2), end="\n")