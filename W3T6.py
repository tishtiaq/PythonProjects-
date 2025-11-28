#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Oct 17 14:44:05 2025

@author: syedtariqishtiaq
"""

### Sixth Task

def character_is_digit(c):
    if c == '0' or c == '1' or c == '2' or c == '3' or c == '4' or c == '5' or c == '6' or c == '7' or c == '8' or c == '9':
        return True
    else:
        return False
    
print(character_is_digit('tariq'))