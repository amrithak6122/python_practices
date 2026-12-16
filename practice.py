"""
excercise 1:
Given three integers a, b and c, write a Python program to find the largest number without using the built-in max() function.
"""
#answer :
"""

a=10
b=25
c=15

if a >=b and a >=c :
    largest = a 
elif b >=a and b>=c :
    largest = b 
else :
    largest = c 

print("the largest number is ",largest)


"""



"""
exercise 2:
Find the smallest of three numbers without using min().

"""
"""

a = 10
b = 25
c = 15  

def smallest(a,b,c):
    if a<=b and a<=c :
        smallest = a
    elif b<=a and b<=c :
        smallest = b
    else :
        smallest = c   

    return smallest
print("the smallest number is ",smallest(a,b,c))

"""

"""
exercise 3:
Check if a number is even or odd.
"""
"""
def check_even_odd(num):
    if num % 2 == 0:
        return "Even"
    else :
        return "Odd"

number = int(input("Enter the number: "))
result = check_even_odd(number)
print(f"The number {number} is {result}.")

"""


"""
exercise 4:
Count the number of positive, negative and zero numbers in a list.

numbers = [10, -5, 0, 20, -8, 0, 15]

def check_positive_negative_zero(numbers):
    positive = 0 
    negative = 0 
    zero = 0 

    for num in numbers :
        if num > 0 :
            positive += 1 
        elif num < 0 :
            negative += 1
        else :
            zero += 1 
    return positive, negative,zero

p,n,z = check_positive_negative_zero(numbers)

print("postive number count =",p)
print("negative number count =",n)
print("zero number count =",z)

"""

"""
exercise 5:

check and count the number of even and odd numbers in a list.


even = 0
odd = 0 
def check_even_odd_count(numbers):
    even = 0
    odd = 0
    for num in numbers :
        if num %2 == 0 :
            even += 1 
        else :
            odd += 1 
    return even , odd 

numbers = [10, 15, 20, 25, 30, 35]

e,o = check_even_odd_count(numbers)

print("even number count =",e)
print("odd number count =",o)

"""