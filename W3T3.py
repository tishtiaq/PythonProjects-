#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Oct 17 13:20:15 2025

@author: syedtariqishtiaq
"""

#### Third Task

import math

def quadratic(a, b, c):
    disc = (b**2 - 4*a*c)
    if disc >= 0:
        x = (-b + math.sqrt(disc))/ 2*a
        y = (-b - math.sqrt(disc))/ 2*a
        return (x , y)
    
    
    else:
         return ((-b/ 2*a) +- ((-disc)**0.5/ (2*a)), 'i')
     


print(quadratic(1, 6, 5))



