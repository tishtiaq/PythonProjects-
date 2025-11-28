#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Oct 24 13:51:31 2025

@author: syedtariqishtiaq
"""

### Week 4 Task 5

def mode(l):
    max_count = 0
    max_val = None
    for i in l:
        if l.count(i)>max_count:
            max_count = l.count(i)
            max_val = i
            
    return max_val
##    return max(l.count(1), l.count(2), l.count(3))


x = [1, 1, 2, 3, 4,75,75,75,75]

print(mode(x))

print(mode([]))


### Alternative, one-liner way of doing it:
    

def faster_mode(l):
    return max(l, key=l.count) 
'''
The code above uses the key function to find which in the list has the highest count 
'''

y = [1, 4,33,5,46,57,678,3,3,56,77,7,43,7,7]

print(faster_mode(y))





