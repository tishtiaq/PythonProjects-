#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Oct 31 13:17:42 2025

@author: syedtariqishtiaq
"""

### Week 5 Task 3

def word_lengths(s):
    
    text = s.split()
    ll = [len(word) for word in text]
    sum = 0
    for e in ll:
        sum +=e
    return (sum, ll)
    
s = 'this is a trial run'
print(f"the total number of letters is {word_lengths(s)}")
print(word_lengths(s))










