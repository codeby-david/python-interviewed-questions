#QUESTION ONE: Reverse a string without using slicing.
def reverse_string(s):
    result = ""
    for char in s:
        result = char + result
    return result

print(reverse_string("Python"))  # nohtyP

#QUESTION TWO: Check if a number is prime.
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            return False
    return True

print(is_prime(29))  # True

#QUESTION THREE:Find the second largest number in a list.
def second_largest(nums):
    unique_nums = list(set(nums))  # remove duplicates
    unique_nums.sort()
    return unique_nums[-2]

print(second_largest([10, 20, 4, 45, 99, 99]))  # 45


