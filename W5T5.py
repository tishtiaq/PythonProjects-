#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Oct 31 13:57:37 2025

@author: syedtariqishtiaq
"""

### Week 5 Task 5 (Long Task 1)

def wrap(s, width):
    
    outstring = ''
    
    linelen = 0
    
    for word in s.split():
        wordlen = len(word)
        
        if wordlen > width:
            return
        
        if linelen + wordlen + 1 > width:
            outstring += '\n'
            linelen = 0 
        
        outstring += word+' '
        
        linelen += wordlen + 1
        
    return outstring

s = "Mathematics is a field of study that discovers and organizes methods, theories and theorems that are developed and proved for the needs of empirical sciences and mathematics itself."
print(wrap(s, 40))
        
    
           






















