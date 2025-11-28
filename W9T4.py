#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Nov 28 14:42:52 2025

@author: syedtariqishtiaq
"""

# Week 9 Task 4


def mandelbrot(c):
    
   
     
    if abs(c) >= 2:
        return False
    
    else:
        for i in range(10):
            z = 0
            z = (z**2) + c
            print(z)
    
    return z

print(mandelbrot(complex(-1, 0.2)))






















