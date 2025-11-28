#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Nov 24 17:29:37 2025

@author: syedtariqishtiaq
"""

# Coursework1 Redone

'''
Problem 1

In the Gregorian calendar, the ith month (i=1 for 
January, i=2 for February) has 31 days if either 
i is odd and smaller than eight, or if i is even 
and greater than seven. Write a function long_month 
that takes the month number i from 1 to 12 and returns 
a Boolean value True if the month has 31 days, and 
False if it does not.
'''

def long_month(i):
    if i % 2 == 0 and i > 7:
        return True
        
    
    elif i % 2 == 1 and i < 8:
        return True
        
    else:
        return False

print(long_month(12))

'''
# Problem 2

Write the code for palindrome_int function, which 
should take a positive integer and return a 
Boolean value True if the decimal representation 
of that number is a palindrome (reads the same 
forwards and backwards), and False otherwise. 
For example, 8, 11 and 34743 are palindromes.

'''

def palindrome_int(number):
    
    string = str(number)
    string_backwards = string[::-1]
    number_backwards = int(string_backwards)
    return number == number_backwards

print(palindrome_int(58))


'''
# Problem 3

Write the code for the perfect function, which 
should take a positive integer and return the 
Boolean value True if m is a perfect number and 
False otherwise.

A perfect number is a positive integer that is 
equal to the sum of its proper divisors (that is, 
all divisors including 1 but not including the 
number itself).

'''

def perfect_num(x):
    count = 0
    for i in range(1, x):
        if x % i == 0:
            count += i
        
        else:
            pass
        
    return count == x

print(perfect_num(496))



