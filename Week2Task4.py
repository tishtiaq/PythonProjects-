#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Oct 10 14:03:54 2025

@author: syedtariqishtiaq
"""

for number in range(1, 13):
    for product in range(number, number * 13, number):
        print(f"{product:>4d}", end="")
    print()
    


