# 문제1. 
# 사용자로부터 문자열을 입력받아 변수 message 라는 변수에 할당하세요.  
# 이 문자열의 길이를 출력하고, 첫 번째 문자와 마지막 문자를 출력하는 코드를 
# 작성하세요.

print("문자열을 입력받으면 길이를 출력하고, 첫 번째 문자와 마지막 문자를 출력합니다.")

message=input("문자열 입력:")

print("문자열의 길이: {}".format(len(message)))
print("첫 번째 문자: {}".format(message[0]))
print("마지막 문자: {}".format(message[-1]))



