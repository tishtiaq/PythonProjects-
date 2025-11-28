#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Nov 21 13:42:13 2025

@author: syedtariqishtiaq
"""

### Week 8 Task 2

filename = 'counter.txt'
counter = 0

try:
    with open(filename, mode = 'r', encoding='utf8') as f:
        firstline = f.read()
        firstlineint = int(firstline)
        newlineint = firstlineint + 1
        stringnewline = str(newlineint)
    
except OSError:
    pass
    
except ValueError:
    pass


counter += 1


try:       
    with open(filename, mode = 'w', encoding='utf8') as f:
        f.write(str(counter))
    
except OSError:
    print('File error')


















