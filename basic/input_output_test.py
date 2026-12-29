#파이썬에서 표준입출력
#표준입력
#input으로 입력을 받으면 문자열타입
#입력 받은 값을 이용해서 숫자 연산을 하려면 int()를 이용해서 숫자로 타입을 변경하고 작업
num1 = int(input("숫자1:"))
num2 = int(input("숫자2:"))
result = num1 + num2 # + 연산자를 문자열에 적용하면 연결연산자
print("result=", result)
#표준출력
print(num1, num2)

#print로 출력되는 값과 값 사이에 구분 문자열을 주고 싶은 경우
print(num1, num2, sep=", ")
# end매개변수에 값을 주면 출력이 완료되고 end 매개변수에 지정한 값이 자동으로 추가
# end매개변수의 기본값은 /n
print(num1, num2, end="     ")
print(num1, num2)
