# 문제9. 
# 프로그램 사용자로부터 두 개의 실수를 입력 받아서 2개의 변수를 저장하자. 
# 그리고 두 변수의 사칙연산 결과를 출력해보자.

print("두 개의 실수를 입력하면 두 실수의 사칙연산 결과를 출력합니다.")
input_a = float(input("첫 번째 실수:"))
input_b = float(input("두 번째 실수:"))

print(f"덧셈 결과:{input_a + input_b}")
print(f"뺄셈 결과:{input_a - input_b}")
print(f"곱셈 결과:{input_a * input_b}")
print(f"나눗셈 결과:{input_a / input_b}")