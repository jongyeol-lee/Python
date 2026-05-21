# 문제1. 세 개의 정수를 인자로 전달받아서 그 중 가장 큰 수를 반환하는 함수와 가장 작은 수를 반환하는 함수를 정의해 보자.
# 그리고 이 함수를 호출하는 프로그램도 작성해보자.
# [파이썬 내장함수 min, max를 직접 만들어 보아요. 함수의 이름은 각자 적절한 식별자를 명명하시오.]

num1= int(input("첫 번째 정수:"))
num2= int(input("두 번째 정수:"))
num3= int(input("세 번째 정수:"))

def my_max(num1,num2,num3):
    if num1>=num2 and num1>=num3:
        return num1
    elif num2>=num3:
        return num2
    else:
        return num3

big= my_max(num1,num2,num3)
print(f"가장 큰 수:{big}")

def my_min(num1,num2,num3):
    if num1<=num2 and num1<=num3:
        return num1
    elif num2<=num3:
        return num2
    else:
        return num3

small= my_min(num1,num2,num3)
print(f"가장 작은 수:{small}")







