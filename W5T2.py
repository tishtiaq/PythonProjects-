#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Oct 31 13:13:13 2025

@author: syedtariqishtiaq
"""

### Week 5 Task 2

def string_palindrome(s):
    
    return s.lower() == s[::-1].lower()

### ^^or could have written string.upper, to convert all to uppercase instead

    
print(string_palindrome("Malayalam"))












