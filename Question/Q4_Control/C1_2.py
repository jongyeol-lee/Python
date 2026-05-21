# 문제2. 
# 사용자로부터 정수 2개를 입력받아서 둘 중 작은 값을 구하여 출력하는 프로그램을 
# 작성하시오.  
# 단, 같은 값이면 그 값이 출력되도록 하시오.

num1= int(input("첫 번째 정수:"))
num2= int(input("두 번째 정수:"))

if(num1<num2):
    print("둘 중에 작은 값:", num1)
elif(num2<num1):
    print("둘 중에 작은 값:", num2)
elif(num1==num2):
    print(f"둘 다 같은 값입니다: {num1},{num2}")