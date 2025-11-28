#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Nov 23 12:41:10 2025

@author: syedtariqishtiaq
"""

### Past paper for in-person exam


# Question 1

def hyp(a, b):
    
    return (((a**2)+(b**2))**0.5)


print(hyp(1,1))



# Question 3

def count_multiples (lst , n):
    y = []
    for i in range(1, n+1):
        for x in lst:
            if i % x == 0:
                if i not in y:
                    y.append(i)
                break
            
        
    return sum(y)
   
print(count_multiples([2, 3], 9))

 







































