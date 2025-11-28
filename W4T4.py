#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Oct 24 13:36:31 2025

@author: syedtariqishtiaq
"""

### Week 4 Task 4

def median(l):
    if len(l) % 2 == 0:
        return ((l[(len(l)//2)-1] + l[len(l)//2])/2)
    
    elif len(l) % 2 == 1:
        return l[int(len(l))//2]
    
   
    else:
        return None
    
x = [1, 2, 3]

print(median(x))






