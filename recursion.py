# basic recursion pattern
def recursive_function(input):
    if base_condition:
        return base_value

    smaller_result = recursive_function(smaller_input)

    return combine(input, smaller_result)


def count(n):
    if n == 0:
        return

    print(n)
    count(n - 1)
    print(n)
count(3)
# result
# 3
# 2
# 1
# 1
# 2
# 3
# - Going down: Each function calls another function.
# - Coming back (unwinding): Once the base case is reached, previous function calls resume execution.

def calculate(n):
    if n == 1:
        return 1

    return n + calculate(n - 1)
print(calculate(4)) # 10

def mystery(n):
    if n == 0:
        return 0
    return mystery(n - 1) + mystery(n - 1) + 1
print(mystery(3))

# mystery(3)
#     mystery(2)
#         mystery(1)
#             mystery(0)
#             mystery(0)
#         mystery(1)
#             mystery(0)
#             mystery(0)
#     mystery(2)
#         mystery(1)
#             mystery(0)
#             mystery(0)
#         mystery(1)
#             mystery(0)
#             mystery(0)

# Function	Number of calls
# mystery(3)	1
# mystery(2)	2
# mystery(1)	4
# mystery(0)	8
# Total	      15

# - mystery(0) returns 0.
# - mystery(1) returns 0 + 0 + 1 = 1.
# - mystery(2) returns 1 + 1 + 1 = 3.
# - mystery(3) returns 3 + 3 + 1 = 7.


def reverse(s):
    n = len(s)
    if n <= 1:
        return s
    return s[n-1] + reverse(s[0:n-1])


def findMax(nums):
    n = len(nums)
    if n == 1:
        return nums[0]
    remaining_max = findMax(nums[1:])
    if nums[0] >= remaining_max:
        return nums[0]
    else:
        return remaining_max


def isPalindrome(s,i,n):
    if i>=n//2:
        return True
    if s[i]!=s[n]:
        return False
    return isPalindrome(s,i+1,n-1)    
print(isPalindrome("racecar",0,6))
print(isPalindrome("hello",0,4))

