#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Nov  4 12:03:15 2025

@author: syedtariqishtiaq
"""

### Week 1 Tasks 

### Reviewing old material 

"""Write a program to iterate over the numbers 1 to 10 and 
display the squares of each of these numbers"""
'''
for i in range(1, 11):
    print(i, i**2)
'''  
    
'''Write a Python program to display the first 40 terms of the 
Fibonacci sequence


for i in range (0, 40):
    a = 0
    b = 1
    a = b
    b = a + b
     
    
print(a, b)
 '''   
    
def fib(i):
    if i == 0:
        return 0
    elif i == 1:
        return 1
    else:
        return fib(i-1)+fib(i-2)

def fib2(x):
    if x == 0:
        return 0
    elif x == 1:
        return 1
    
    a = 0
    b = 1
    for i in range(0, x-1):
        c = a + b 
        a = b
        b = c 
        print(f'i={i}: (a, b, c) = ({a}, {b}, {c})')
    
    return c

def fib_wrapper(i, recursive):
    if recursive:
        return fib(i)
    else:
        return fib2(i)
        
for i in range(0,40):
    print(f'the {i}th fib number is {fib_wrapper(i,False)}')
    














