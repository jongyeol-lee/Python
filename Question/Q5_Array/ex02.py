# 문제 2. 
# 사용자로부터 정수형 숫자 하나를 입력받자. 이 입력된 숫자 만큼 사용자로 부터 
# 문자열을 입력받아 리스트에 저장하도록 해보자. 
# 입력된 문자열들이 잘 저장되어 있는지 확인하기 위해 배열의 각 요소들을 for in 
# 반복문으로 차례로 출력해보자.

print("입력된 숫자 만큼 문자열을 입력받습니다.")
strings= []
num= int(input("정수형 숫자 입력:"))

for _ in range(num):
    text = input("문자열을 입력하세요:")
    strings.append(text)

for item in strings:
    print(item)

