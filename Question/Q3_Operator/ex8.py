# 문제1 
# 두 개의 문자열 변수 s1 과 s2를 사용자로부터 입력 받는다.  
# s1과 s2 연결하고, s2를 3번 반복하는 코드를 작성하세요. 
# 입력값 예) 
# s1= “Hello” 
# s2= “Python” 
# 출력 
# Hello Python 
# PythonPythonPython

print("두 개의 문자열 변수 s1 과 s2를 입력 받으면")
print("s1 과 s2 를 연결하고, s2를 3번 반복하는 프로그램입니다.")


s1=input("s1:")
s2=input("s2:")


print("{} {}".format(s1,s2))
print("{}".format(s2*3))