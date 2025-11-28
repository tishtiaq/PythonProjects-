#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Nov 28 13:04:57 2025

@author: syedtariqishtiaq
"""


# Week 9 Task 1

import copy 


def transpose_in_place(A):
    
    n = len(A)
    B = copy.deepcopy(A)
    
    for i in range(n):
        for j in range(i+1, n):
            B[i][j], B[j][i] = B[j][i], B[i][j]
    
    return B

A = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    
print('A =',A ,', A transpose =',transpose_in_place(A))




























