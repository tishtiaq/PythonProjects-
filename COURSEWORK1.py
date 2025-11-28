#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''
Created on Mon Oct 20 10:47:05 2025

@author: syedtariqishtiaq


MATH20621 - Coursework 1
Student name: Syed Ishtiaq
Student id:   11613685
Student mail: syed.ishtiaq@student.manchester.ac.uk


# Problem 1

In the Gregorian calendar, the ith month (i=1 for January, 
i=2 for February) has 31 days if either i is odd and smaller
than eight, or if i is even and greater than seven. Write a 
function long_month that takes the month number i from 1 to 12 
and returns a Boolean value True if the month has 31 days, and 
False if it does not.

'''

def long_month(month):
    i = month 
    if (i < 8 and i % 2 == 1) or (i > 7 and i % 2 == 0):
            return True 
    else:
        return False
     
print(long_month(12))

'''

# Problem 2

Write the code for palindrome_int function, which should take a 
positive integer and return a Boolean value True if the decimal 
representation of that number is a palindrome (reads the same 
forwards and backwards), and False otherwise. For example, 8, 11 
and 34743 are palindromes.

'''

def palindrome_int(n):
    number = n
    m = 0 
    while n > 0:
          m *= 10
          m += n % 10
          n //= 10

    return number == m 
    

print(palindrome_int(75657))

'''

# Problem 3

Write the code for the perfect function, which should take a 
positive integer and return the Boolean value True if m is a 
perfect number and False otherwise.

A perfect number is a positive integer that is equal to the sum 
of its proper divisors (that is, all divisors including 1 but not including the number itself).

'''

### NOTE: examples are 6, 28, 496, 8128

def is_perfect(m):
    if m <= 1:
        return False 
   
    factor_count = 1
    for i in range(2, int(m**0.5) + 1):
        if m % i == 0:
            factor_count += i
            if i != m // i:
                factor_count += m // i
            
            
    return factor_count == m
        
print(is_perfect(28))

'''

# main() function for all the testing
def main():
    # TODO (optional): do any testing you wish here
    # This main function will not be assessed

    print("should return False:   ", long_month(2))
    print("should return True:   ", palindrome_int(11))

main() # call main() function to run all tests

'''









