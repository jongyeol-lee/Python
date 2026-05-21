# 키보드 입력 : input()  과제 
# 문제6. 
# 프로그램 사용자로부터 두개의 정수를 입력받아서 두 수의 뺄셈 과 곱셈의 결과를 
# 출력하는 프로그램을 작성해 보자.

print("두 개의 정수를 입력하면 두 수의 뺄셈과 곱셈의 결과를 출력합니다.")

num1= int(input("첫 번째 정수 입력: "))
num2= int(input("두 번째 정수 입력: "))

num3= num1 - num2
num4= num1 * num2

print(f"{num1} - {num2} = {num3}")
print(f"{num1} * {num2} = {num4}")