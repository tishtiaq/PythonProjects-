#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Oct 17 12:58:43 2025

@author: syedtariqishtiaq
"""

#### First task


import math

def sinc(x):
    if x == 0:
        return 1
    else:
        return math.sin(x)/ x

print(sinc(1/2))

