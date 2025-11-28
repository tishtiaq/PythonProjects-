#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Nov 21 13:06:33 2025

@author: syedtariqishtiaq
"""

### Week 8 Task 1



nameofF = 'file.txt'

try:
    with open(nameofF, mode = 'r', encoding='utf8') as f:
        
        lines = list(f)
        
    with open(nameofF, mode = 'r', encoding='utf8') as f:
        f.write(''.join(reversed(lines)))
        
    

except OSError:
    print('File error')




















