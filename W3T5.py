#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Oct 17 14:02:43 2025

@author: syedtariqishtiaq
"""

### Fifth Task


def prime_sextuplet(p):
        count = 0
        for i in range(2,int(p)):
            if p % i == 0 or (p+4) % i == 0 or (p+6) % i == 0 or (p+10) % i == 0 or (p+12) % i == 0 or (p+16) % i == 0:
                return False
        else:
            count += 1
            return True
        
print(prime_sextuplet(97), sum)





