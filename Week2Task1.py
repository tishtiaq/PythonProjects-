#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Oct 10 13:32:15 2025

@author: syedtariqishtiaq
"""

for y in range(1 , 101):
    if y % 3 == 0 and y % 5 == 0:
        print("FizzBuzz")
    elif y % 3 == 0:
        print("Fizz")
    elif y % 5 == 0:
        print("Buzz")
    else:
        print(y)
        
    
    