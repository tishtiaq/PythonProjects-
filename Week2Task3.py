#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Oct 10 13:37:23 2025

@author: syedtariqishtiaq
"""


import math

for i in range(0 , 21):
      print(math.tanh(i*0.1) , (math.exp(i*0.1)-math.exp(-i*0.1))/(math.exp(i*0.1)+math.exp(-i*0.1)))


## can modify to make more simple by allowing e = math.exp(x) and em = math.exp(-x)




