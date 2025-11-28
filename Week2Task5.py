#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Oct 10 14:07:46 2025

@author: syedtariqishtiaq
"""

'''
for i in range(1, 4):
    if (4 % i) == 0:
        print("PRIME!!")
    else:
        print("NOT PRIME!!")

        '''

n = 5683
i =2 
isComposite = False
while i**2 <= n and not isComposite:
    if n % i == 0:
        isComposite = True
        
    i += 1 
    
if isComposite:
    print(n, 'is composite')
else:
    print(n, 'is prime')