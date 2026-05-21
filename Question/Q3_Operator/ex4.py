# 문제4. 
# 사용자로부터 정수 3개를 입력받아서 정수 3개의 합, 평균을 구해서 출력하는 프로그램을 
# 작성하여 보자. 단, 평균은 소수점이하의 숫자도 출력되도록 한다.

print("정수 3개를 입력 받으면 정수 3개의 합, 평균을 출력합니다.")

num1=int(input("첫 번째 정수:"))
num2=int(input("두 번째 정수:"))
num3=int(input("세 번째 정수:"))

num4=num1+num2+num3
num5=num4/3

print("세 정수의 합:{}".format(num4))
print("세 정수의 평균{:f}".format(num5))