#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Oct 17 13:15:12 2025

@author: syedtariqishtiaq
"""

### seats code 520099


### Second Task

def limit(x, a, b):
    if a < x < b:
        return x
    elif x < min(a, b):
        return min(a, b)
    elif x > max(a, b):
        return max(a, b)
    else:
        return None
    
print(limit(0.36346574819, 0, 1))

