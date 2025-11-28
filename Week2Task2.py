#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Oct 10 13:35:01 2025

@author: syedtariqishtiaq
"""

for i in range(1 , 101):
    if i % 5 == 0 and i % 7 == 0:
        print("BuzzBash")
    elif i % 7 == 0:
        print("Bash")
    else:
        print(i)
        
