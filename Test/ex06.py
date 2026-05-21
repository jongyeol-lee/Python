# p.275

# def print_3_times():
#     print("안녕하세요")
#     print("안녕하세요")
#     print("안녕하세요")

# print_3_times()
# print()

# p.276

# def print_n_times(value, n):
#     for i in range(n):
#         print(value)

# print_n_times("안녕하세요", 5)
print()

# p.278

# def print_n_times(n, *values):
#     # n번 반복합니다.
#     for i in range(n):
#         # values는 리스트처럼 활용합니다.
#         for value in values:
#             print(value)
#         # 단순한 줄바꿈
#         print()

# # 함수를 호출합니다.
# print_n_times(3, "안녕하세요", "즐거운", "파이썬 프로그래밍")
print()

# p.279

# def print_n_times(value, n=2):
#     # n번 반복합니다. 
#     for i in range(n):
#         print(value)

# # 함수를 호출합니다.
# print_n_times("안녕하세요")
print()

# p.283

# def print_n_times(*values, n=2):
#     # n번 반복합니다.
#     for i in range(n):
#         # values는 리스트처럼 활용합니다.
#         for value in values:
#             print(value)
#         # 단순한 줄바꿈
#         print()

# # 함수를 호출합니다.
# print_n_times("안녕하세요", "즐거운", "파이썬 프로그래밍", n=3)
print()

# p.283

# p.293

# 함수를 선언합니다.
def factorial(n):
    # 변수를 선언합니다.
    output = 1
    # 반복문을 돌려 숫자를 더합니다.
    for i in range(1, n + 1):
        output *= i
    # 리턴합니다
    return output

# 함수를 호출합니다.
print("1!:", factorial(1))
print("2!:", factorial(2))
print("3!:", factorial(3))
print("4!:", factorial(4))
print("5!:", factorial(5))






























