#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Oct 13 20:03:12 2025

@author: syedtariqishtiaq
"""

## Practice

def dbl(x):
    return x*2

def is_prime(x):
    it_is = True
    for i in range(2, x-1):
        if x % i == 0:
          print(f"{x} is divisible by {i}")
        else:
           print(f"{x} is not divisible by {i}")
    return (it_is)

x = 21
y = is_prime(x)
z = dbl(x) + 42
print(f"checking whether {x} is a prime. {y} {z}")    
    
 




