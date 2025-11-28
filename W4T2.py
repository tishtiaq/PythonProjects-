#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Oct 24 13:08:50 2025

@author: syedtariqishtiaq
"""

### Week 4 Task 2


def multiply_in_place(lst, x):
    for i in range(len(lst)):
        lst[i] = x*lst[i]
        
my_list = [1, 2, 3]
    
multiply_in_place(my_list, 72)

print(my_list)



