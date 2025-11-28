#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Nov 28 13:59:13 2025

@author: syedtariqishtiaq
"""

# Week 9 Task 3


import itertools

total_count = 0
count_of_a = 0
for l in itertools.combinations('MANCHESTER', 5):
    total_count += 1
    
    if l.count('A') == 1 and l.count('E') == 0:
        count_of_a += 1

  
print(count_of_a)
print(total_count)
print('The probability of finding an A and not an E is', (count_of_a/total_count))


    
    
























